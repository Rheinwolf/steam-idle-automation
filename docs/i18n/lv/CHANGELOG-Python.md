# Izmaiņu žurnāls – Steam Idle Automation (datora programma)

> 🌍 [English](../../CHANGELOG-Python.md) · Latviešu

Versijā, kuras šeit trūkst, šai programmai izmaiņu nav.

## [4.1.4] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Pievienots – Demoversijas paliek ārpusē, un tām ir sava rūtiņa
- **Lietotnes, rīki un demoversijas atsevišķi:** katram tagad ir sava rūtiņa visur, kur tos līdz šim izvēlējās kopā. Demoversijas sākumā ir izslēgtas, un, kad kaut kas tās ieslēdz, parādās neliela piezīme.
- **Īsta pārbaude:** kas ir demoversija, saka paša Steam dati, nevis nosaukums. Kamēr demoversijas ir izslēgtas, neviena nesaņem spēles laiku, lai kā to sāktu. Gaida arī nosaukumi, kurus Steam neatpazīst, un jūs redzat, cik to ir.
- **Bezmaksas pakotnes:** pirms pievienošanas katrā pakotnē pārbauda, vai tajā nav demoversiju.
- **Testi:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Labots – Programma vairs nesastingst
- **Vairs nekādas sastingšanas:** kopš v4.0.0 dzīvais mezgls un spēļu attēlu ielāde varēja mūžīgi gaidīt viens otru. Logs sastinga, procesors strādāja gandrīz ar 100 %, un tālruņa lietotne sauca datoru par bezsaistē esošu. Tagad neviens negaida otru.
- **Mezgls tāpēc izslēgts?** Varat to atkal ieslēgt.
- **Testi:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Pievienots – Pirkt trūkstošās kārtis: pabeidziet iesāktos komplektus un redziet, ko tas dod jūsu Steam līmenim
- **Pabeidziet, ko esat sācis:** saraksts tagad rāda tikai to, kā vēl trūkst katra komplekta nākamajai nozīmītei, tāpēc no 22 kārtīm komplektā paliek sauja. Skaits līdz izvēlētajam nozīmītes līmenim ir viena pieskāriena attālumā.
- **Kārtojiet pa savam:** vismazāk trūkstošo kāršu, lētākie, visvairāk spēlētie vai pēc nosaukuma, tagad arī tālrunī.
- **Ko tas dod:** lapa pasaka, cik nozīmīšu un aptuveni cik naudas vajag nākamajam Steam līmenim un cik XP dod visi atvērtie komplekti kopā. Pilnie komplekti un kārtis, kas vēl krīt par velti, tiek skaitīti atsevišķi.
- **Testi:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Pievienots – Dzīvais mezgls pārskatā
- **Viens skatiens pasaka, kas darbojas:** katra darbojošā spēle ir gaismas punkts, kas ceļo pa tērauda stieplēm, oranžs stundām un zils sasniegumiem. Zaļš punkts ir ceļā, kamēr tiek pievienotas bezmaksas pakotnes. Kamēr kaut kas darbojas, telpā šūpojas arī pats mezgls; kad nekas nedarbojas, tas stāv kā auksts tērauds un nepatērē skaitļošanas jaudu.
- **Jaunumi kā gaisma:** katrs jauns sasniegums vienreiz sūta cauri visam mezglam zilu gaismas gredzenu, katra jauna bezmaksas pakotne – zaļu.
- **Izlemjat jūs:** iestatījumos sadaļā “Dizains” mezgls var kustēties, stāvēt uz vietas vai būt izslēgts. Mazā logā tas pārceļas uz flīzi “Pašlaik darbojas”, tāpēc saraksts nezaudē nevienu rindu.
- **Testi:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Labots – Pirkt trūkstošās kārtis: dators nolasa katra komplekta cenas
- **Visi, ne tikai pirmie desmit:** dators tagad pamazām nolasa visu atbilstošo komplektu cenas neatkarīgi no tā, vai tālrunis ir atvērts. Tas jautā pietiekami lēni priekš Steam, tāpēc garš saraksts prasa dažas stundas, un pēc restartēšanas tas turpina, kur apstājās.
- **Veca cena paliek redzama, ar datumu:** agrāk tā pēc sešām stundām pazuda un atgriezās kā “cena nav zināma”. Grozs joprojām nekad netiek pildīts ar vecām cenām; dators vispirms vēlreiz pajautā Steam.
- **Redzat, cik tālu ir:** dators un tālrunis rāda, piemēram, “120 no 507” un pasaka, kāpēc cenas vēl trūkst.
- **Testi:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Labots – Logs paliek sasniedzams, kad monitorus izslēdz un ieslēdz
- **Atpakaļ savā vietā:** kad monitorus izslēdz vai ieslēdz, Windows mētā logu apkārt. Aptuveni trīs sekundes pēc tam, kad viss nomierinās, programma to noliek atpakaļ tur, kur tas bija, tajā pašā monitorā.
- **Virsraksta josla paliek ekrānā:** dažas lapas padarīja logu augstāku par monitoru, un tas auga uz augšu, līdz virsraksta joslu vairs nevarēja aizsniegt. Tagad to nespēj neviena lapa.
- **Turēts F11 skaitās vienreiz:** agrāk tas pārslēdza starp pilnekrānu un logu līdz pat 31 reizei sekundē, un uzdevumjosla raustījās līdzi.
- **Testi:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Pievienots – Divpadsmit sīkumi no vecā loga ir atpakaļ
- **Pajautā, pirms sāp:** “Dzēst pierakstīšanās profilu” tagad vispirms pajautā. Un, ja dzēšat Steam katalogu, jautājums jau iepriekš pasaka, ka tā atkārtota ielāde ilgst aptuveni pusstundu.
- **Pasaka skaļi:** ja iestatījumus neizdodas saglabāt, paziņojums paliek redzams, līdz tas izdodas, un programma mēģina vēlreiz katru minūti. Žurnālā tagad rakstīts, kad izpilde pāriet gaidstāvē un kāpēc sākums vēl gaida cenas vai iziešanas laikus.
- **Bezmaksas pakotnes:** sadaļā “Veidi” izslēdziet “Izmantot Steam veikala meklēšanu”, un tiks apstrādāts tikai jūsu ielīmētais SteamDB saraksts. Zem saraksta redzat, kuras rindas ir ekrānā.
- **Paskaidrojumi un taustiņš:** padomi ir atpakaļ pie sākuma pogām, pie dublēšanas, veikala meklēšanā un virs ikonas blakus pulkstenim. Taustiņš Delete izņem spēli no spēlēšanas saraksta, un žurnāls atkal pieraksta vairāk izmaiņu.
- **Testi:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Pievienots – Jūs nosakāt, cik nejaušu pakotņu tiek pārbaudīts pēc noraidījuma
- **Nejaušas pakotnes, ko pārbaudīt pēc noraidījuma:** pēc noraidījuma izšķir 1, 2, 3, 5 vai 10 nejaušas pakotnes vai tik, cik vajag, līdz kāda izdodas. Sākumā ir 2. To atradīsiet sadaļā Iestatījumi › Bezmaksas pakotnes.
- **Viens slēdzis trīs vietā:** “Līdz kāda izdodas” turpina mēģināt arī pauzes laikā, ar arvien garākiem starplaikiem no 1 līdz 10 minūtēm un vienmēr ar citu pakotni. Tas aizstāj veco pārbaudi atpūtas laikā, tās intervālu un automātisko izlaišanu pēc neveiksmēm.
- **Testi:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Labots – Viena noraidīta pakotne vairs neaiztur visas pārējās bezmaksas pakotnes
- **Rinda atkal kustas:** ja Steam noraidīja pakotni, programma otrreiz jautāja iemeslu, nonāca pierakstīšanās lapā un uzskatīja to par Steam aktivizēšanas ierobežojumu. Tagad skaitās Steam pirmā atbilde. Pēc noraidījuma izšķir divas nejaušas pakotnes: ja viena izdodas, atkrīt tikai noraidītā pakotne; ja ne, programma ietur pauzi. Katrā pārbaudē tiek izlozētas citas.
- **Steam paša vārdi ir atpakaļ:** pie pakotnes redzams, ko Steam patiešām teica. Ja trūkst pamatprodukta, pakotne uzreiz pāriet uz “Izlaistās”, bez pauzes.
- **Testi:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Labots – Pilnekrānam ir redzama izeja, un otrs starts neatver otru programmu
- **Durvis ar rokturi:** pēc F11 maksimizēšanas poga tikai pārslēdza starp pilnekrānu un maksimizētu logu. Tagad virsraksta josla rāda “Iziet no pilnekrāna”. Ārā ved arī Esc, dubultklikšķis, maksimizēšanas poga un virsraksta joslas vilkšana, atpakaļ pie iepriekšējā lieluma.
- **Ar vienu pietiek:** ja programma jau darbojas, vēl viens starts priekšā atved tās logu, nevis atver otru programmu, kas tās pašas spēles sāk vēlreiz. Ja tā tieši veras ciet, jaunā pagaida. Žurnāls tagad pasaka, kas to palaida un kā mainās logs.
- **Vairs nesarūk:** logs, ko aizvēra maksimizētu, ar katru startu zaudēja ap 16 pikseļiem. Tagad tas savu lielumu patur.
- **Testi:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Mainīts – Katrs saraksts aizpilda logu, lai cik liels tas būtu
- **Vairs nekādas tukšas vietas:** katrs lielais saraksts tagad iet līdz apakšējai malai, pie spēles laika, sasniegumiem, bezmaksas pakotnēm un visās citās lapās, katrā loga lielumā. Līdz šim augstumu pārējām noteica pilnākā lapa, un zem tām pletās atmata.
- **Tālummaiņa paliek iekšā:** lielāks vai mazāks maina tikai rindas, tekstu un attēlus. Saraksta rāmis nekustas. Rindas joprojām nekad netiek pārgrieztas uz pusēm.
- **Par trim opcijām mazāk:** vienāds augstums, kuri saraksti to dala un noteikts rindu skaits ir prom. Vecās vērtības jūsu iestatījumos vairs neko nedara.
- **Testi:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Labots – Klusie atjauninājumi patur darbvirsmas īsceļu, neizdevies instalētājs to pasaka
- **Jūsu darbvirsma paliek, kā bija:** kad Windows instalētājs darbojas bez loga, piemēram, no skripta vai pakotņu pārvaldnieka, atjauninājums vairs neizdzēš darbvirsmas īsceļu. Arī tāds, ko izdzēsāt pats, neatgriežas. Atjauninājumiem no pašas programmas šīs kļūdas nekad nav bijis.
- **Neizdevies nozīmē neizdevies:** ja instalācija neizdodas, Windows instalētājs bez loga tagad beidzas ar kļūdas kodu, nevis ziņo par panākumiem. Tāpat dara instalētāja logs sistēmā Linux.

- **Testi:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Pievienots – Fontu kauliņš: cits fonts ik pēc dažām minūtēm, stundām, dienām, nedēļām vai mēnešiem
- **Pārsteigums pēc grafika:** ar “Fontu mainīt nejauši” sadaļā “Fonti” logs izlozē jaunu fontu ik pēc 20 minūtēm, ik pēc 3 dienām vai reizi mēnesī, kā gribat. Izslēgts, līdz to ieslēdzat.
- **Jūsu noteikumi:** izvēlieties, kuri fonti piedalās (līdzi nākušie, izlase, tie, kas ir šajā datorā, vai visi), kādi veidi un vai mainās viss, tikai virsraksti vai katra daļa atsevišķi. Neviens fonts neatkārtojas, pirms visi nav bijuši kārtā.
- **Ceļš atpakaļ ir vienmēr:** “Atgriezt manu fontu” piezīmē, ikonas izvēlnē vai Ctrl+Shift+F jūsu fontu atdod uzreiz. Šīs pogas vienmēr ir rakstītas parastajā fontā, pat ja kauliņš uzmeta hieroglifus.
- **Tas netraucē:** piedalās tikai fonti, kas prot rakstīt jūsu valodu, no interneta nekas netiek ielādēts, un maiņa pagaida, kamēr rakstāt, ritināt vai atbildat uz jautājumu. Idlošana no tā neko nemana.
- **Izmēģiniet fontus ar savu tekstu:** sadaļā “Fonti” jūsu testa tekstu var rādīt katrā saraksta rindā (“Arī sarakstā”), ar gataviem paraugiem burtiem un līdziniekiem, piemēram, 0 un O. Labākos atzīmējiet ar zvaigzni.
- **Savas lapas:** iestatījumi tagad beidzas ar “Fonti” un zem tā “Valodas”. Valodas paņem un noņem turpat, bez cita loga, un dialektiem būs savs saraksts.

- **Testi:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Pievienots – Valodas un fonti dzīvo tikai savās mapēs
- **Iemetiet, un tas ir klāt:** ielieciet valodas failu mapē `languages` vai fontu mapē `fonts`, un pēc nākamā starta varat to izvēlēties. Izdzēsiet, un tā vairs nav. Nekas cits nav jāmaina.
- **Trūkst nav drāma:** kas ir salauzts vai kā nav, tiek klusi izlaists, piezīmi uzraksta tikai žurnāls. Ja trūkst izvēlētās valodas, programma runā angliski, citādi jebkurā atrastajā valodā; ja trūkst fonta, tā ņem standarta fontu. Tā startē pat tad, ja abas mapes ir tukšas.
- **Katrs fails runā pats par sevi:** valodas fails pats pasaka savu nosaukumu, rakstības virzienu un skaitļu formātu. Centrālā saraksta vairs nav, tāpēc viens fails nevar paklupināt pārējos.
- **Jūsu pašu faili paliek:** instalētājs, atjauninājumi un lejupielāde tos neaiztiek. Ja izmainījāt programmas valodas failu, jūsu versija tiek noglabāta datu mapē, pirms atjauninājums to aizstāj.
- **Taisni uz mapi:** sadaļā “Pārvaldīt valodas” ir jauna poga, kas atver mapi. Valodas tagad ir alfabēta secībā, angļu pirmā.

- **Testi:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Pievienots – Pārlūka paplašinājums: tirgus vērtības Steam lapās
- **Cik lietas ir vērtas:** tirgus meklēšanā un jūsu inventārā maza zīmīte uz katra priekšmeta rāda, ko par to saņemtu pēc maksas atskaitīšanas un cik tādu jums ir. Vērtības nāk no tā, ko programma jau zina, tāpēc pilna lapa Steam nemaksā nevienu jautājumu. “≈” apzīmē aptuvenu vērtību no visa tirgus saraksta.
- **Priekšmets, kura lapa ir atvērta:** cena, ko saņemat pēc maksas atskaitīšanas, cik jums to ir, izmaiņas 30 dienās un gadā, pēdējā gada amplitūda un pēdējo 24 stundu pārdevumi.
- **Jūsu inventārs:** inventāra lapa rāda, cik priekšmetu jums ir un ko tie dod pēc maksas atskaitīšanas.
- **Nozīmītes:** nozīmītes lapā viens klikšķis uzzina, cik maksā kārtis, kas trūkst nākamajam un augstākajam līmenim. Nākamā poga atver paša Steam pirkuma lapu ar šīm kārtīm.
- **Tikai skatās:** paplašinājums nekad neko nepērk, nepārdod un neapstiprina, to darāt pats platformā Steam. Katru daļu var izslēgt, un jūs izvēlaties, kādu summu zīmītes rāda un no kādas summas tās parādās.

- **Testi:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Labots – Valodas paliek, atvienotas modifikācijas nepazūd, programmas startē droši
- **Salauzts valodas fails paiet malā:** programma tad ņem nākamo labo, nevis rāda robus. Viena neizdevusies lejupielāde vairs neaizkavē pārējās, par kļūdu ziņo vienreiz, nevis atkal un atkal, un, noņemot valodu, kas ir ekrānā, logs vairs nenobrūk.
- **“Programmas jūsu spēlēm” neiestrēgst:** viena programma, kas nestartē, vairs neaptur pārējās, un tāda, kas tieši veras ciet, nākamajai spēlei startē vēlreiz. Iztīrīta vēsture paliek iztīrīta. Sistēmā Linux startē arī īsceļi un vienkārši skripti.
- **Atvienots disks nav pazušana:** “Darbnīcas modifikācijas” vairs neziņo, ka modifikācijas pazudušas, tikai tāpēc, ka trūkst diska. Viena modifikācija, kas neietilpst vai ko nevar nolasīt, vairs nebeidz pārējo kopēšanu.
- **“Fonti” neko neaizmirst:** darbojas fonti ar apostrofu nosaukumā, fonts atvienotā diskā paliek izvēlēts, un pilns disks jums vairs nemaksā ielādēto fontu sarakstu.
- **Aizņemts fails ir tikai aizņemts:** ja “Kauna kaudze”, “Spēļu dienasgrāmata”, “Steam lejupielādes” vai spēlēšanas vēsture brīdi nevar nolasīt savu failu, tās vietā vairs neliek vecāku rezerves kopiju. Sistēmā Windows logs retāk gaida, kamēr kaut kas tiek saglabāts.

- **Testi:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Pievienots – Izvēlieties savu fontu: 60 nāk līdzi, vairāk nekā 1800 pēc vajadzības
- **Katrai daļai savs fonts:** sadaļā “Izskats” → “Fonti” izvēlaties, kādā fontā rakstīts teksts, virsraksti, saraksti un kods. Logs mainās uzreiz, un viens klikšķis atdod parasto fontu.
- **Saraksts, kas tiek galā ar tūkstošiem:** katrs nosaukums ir rakstīts savā fontā, pat pirms to ielādējat. Meklējiet un filtrējiet pēc veida, izcelsmes un rakstības un izmēģiniet savu teikumu jebkurā lielumā.
- **Ielādējiet tikai to, kas patīk:** kopā ar programmu nāk 60 saimes. Vairāk nekā 1800 bezmaksas fontu no Google Fonts var ielādēt pa vienam ar “Ielādēt”, vienmēr pārbaudītus un ar to licenci.
- **Jūsu pašu kolekcija:** ar “Savas mapes” parādāt programmai savas fontu mapes. Tās tiek tikai lasītas, nekas tajās netiek mainīts vai kopēts.
- **Nekādu tukšu lodziņu:** ko fonts neprot rakstīt, piemēram, arābu, hindi vai japāņu, raksta cits derīgs fonts. 19 rakstībām līdzi nāk mazi Noto fonti, ja jūsu sistēmā to nav.

- **Testi:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Labots – Piezīmes nekad netiek pārrakstītas, un neviens palaidējs nezaudē savas spēles
- **Neviens nepārraksta jūsu piezīmi:** pirms “Spēļu piezīmes” saglabā, tās paskatās, kas failā tagad ir. Ja pa to laiku piezīmi mainījis cits dators vai jūsu tālrunis, programma to pasaka, un jūsu teksts paliek logā.
- **Aizvērts nozīmē saglabāts:** piezīmes logs aizveras tikai tad, kad piezīme tiešām ir saglabāta. Fails, kas brīdi ir aizņemts, vai cits Steam konts jums tekstu vairs nemaksā, un tas nekad nenonāk nepareizajā kontā.
- **Atgādinājumi skaita pareizi:** miega režīms un pārgriezts pulkstenis spēles laiku vairs nesabojā, un piezīme, ko pārrakstījāt, tiek parādīta vēlreiz.
- **Viens salauzts fails nevienu neaptur:** ja palaidējam ir fails, ko nevar nolasīt, “Spēles no citiem veikaliem” joprojām rāda visu no pārējiem tā failiem, bet pārējo patur no pagājušās reizes. Līdz šim varēja trūkt visu šī palaidēja spēļu.
- **Jaunums ir tikai jaunums:** palaidējs, ko lasa pirmo reizi, cits salīdzināšanas veids vai otrs dators ar to pašu mapi vairs nenes ziņojumus par spēlēm, kas jums ir jau gadiem.
- **Paslēpts paliek paslēpts:** paslēpta spēle vairs neparādās sadaļā “Spēles no citiem veikaliem”, ja tā nāk tikai no ģimenes bibliotēkas vai jūsu bibliotēka vēl ielādējas. Stundas redzamas ar vienu decimālzīmi, tāpēc pusstunda vairs nav “0 h”.

- **Testi:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Labots – Steam mākonis tiešām tiek kopēts, un spēlētāju skaits zina, kas ir parasti
- **Kopijas tiešām top pašas:** kas ik pēc dažām dienām atvēra “Saglabājumi Steam mākonī”, tas automātisko kopēšanu visu laiku atlika. Un pēc kļūdas, apturēšanas vai programmas beigām tā tagad turpina pēc dažām stundām vai nākamajā startā, nevis tikai pēc dienām.
- **Viena salauzta lapa nevienu neaptur:** ja Steam nevar parādīt vienas spēles failus, visas pārējās tomēr tiek nokopētas. Un, ja Steam pārbūvē savu lapu, programma vairs neapgalvo, ka tai ir pilna kopija.
- **Divi konti, divas mapes:** ja vienā datorā tā pati spēle pieder diviem kontiem, katrs dabū savu mapi. Līdz šim viens varēja izstumt otra saglabājumus no vecākajām versijām.
- **Dīvaini nosaukumi, dziļas mapes:** faili ar diakritiskajām zīmēm vai atstarpēm adresē atnāk, un tāpat ļoti gari ceļi sistēmā Windows.
- **Nekādas bezgalīgas gaidīšanas:** tīkla disks, kas nekad neatbild, datoru vairs netur ieslēgtu. Un spēle, ko atverat, kamēr Steam vēl tiek vaicāts, tagad rāda savus failus, nevis tukšu sarakstu.
- **“Spēlētāju skaits” mācās arī tad, ja skatās reti:** ja paskatījās ik pēc piecām dienām vai retāk, parastais skaits nekad nebija zināms. Spēles bez atbildes vairs neaizkavē visas pārējās, un spēle, kas pamostas no nulles, ir pašā augšā.
- **Izslēgts nozīmē izslēgts:** ja “Spēlētāju skaits” izslēdzat skatīšanās laikā, tā beidzas uzreiz. Lielas bibliotēkas saglabājot vairs neaptur logu, un izejot nekas nepazūd.

- **Testi:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Labots – Palaišanas opcijas paliek veselas, paroles paliek slēptas, un neviens DLC netiek izlaists
- **Paroles paliek datorā:** “Palaišanas opcijas” tās tagad tālrunim paslēpj arī tad, ja tās ir vienpēdiņās, aiz semikola vai tīmekļa adresē.
- **Pievieno tikai trūkstošo:** veidne ar `-novid -nojoy` vairs neieliek `-novid` divreiz. Mainīgie, piemēram, `PROTON_LOG=1`, paliek pašā priekšā, citādi spēle nebūtu startējusi.
- **Nekas netiek izdzēsts kļūdas pēc:** ja rediģējat vairākas spēles ar dažādām palaišanas opcijām un tukšā rindā nospiežat OK, visas paliek, kā bija. Kaut ko izņemot, vairs netiek aiztiktas spēles, kurām tā nekad nav bijis.
- **Gatavs uzreiz:** palaišanas opcijas atveras arī pirms bibliotēkas ielādes. Ko maināt pašā Steam, tiek pamanīts arī tad, kad cita izmaiņa vēl gaida.
- **“Jūsu spēļu DLC” serverī:** bez loga lapa vienmēr rakstīja, ka nav savienojuma ar Steam. Tagad tā jūsu DLC rāda arī tur.
- **Skaitās katrs DLC:** spēles ar vairāk nekā 500 DLC tika apcirptas, Train Simulator to ir gandrīz 900. Un pie tūkstošiem atlaižu logs vairs nestāv sekundēm ilgi.
- **Nekādas maldīgas trauksmes:** ja maināt veikala valsti, par jaunu atlaidi vairs netiek ziņots katrs DLC. Opcija, ko maināt skatīšanās laikā, vairs netiek aizmirsta.

- **Testi:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Labots – Idlošana pēc lejupielādes vienmēr atgriežas, un “Apturēt visu” sasniedz katru jautājumu Steam
- **Ceļa došana vienmēr beidzas:** ja Steam mape pārstāja atbildēt, piemēram, izslēgts tīkla disks, idlošana varēja palikt pauzē uz visiem laikiem. Tagad vienmēr ir spēkā jūsu noteiktais garākais laiks.
- **“Steam lejupielādes” palaiž garām mazāk:** mazs atjauninājums, kas sākās un beidzās starp diviem skatiem, tagad parādās sarakstā. Spēles, ko ignorējat, joprojām skaitās, kad programma pārbauda, vai Steam ir aizņemts, un atpakaļ pagriezts pulkstenis vairs nejauc ātrumu.
- **Opcijas darbojas uzreiz:** ja izslēdz vērošanu, beidzas arī ceļa došana, un dators vairs netiek turēts nomodā. Cik ilgi sarakstu glabāt, ir spēkā tūlīt, un “Paskatīties tagad” rāda rezultātu arī tad, kad vērošana ir izslēgta.
- **“Apturēt visu” sasniedz visu:** tas tagad aptur arī jautājumus sadaļai “Vairs nav nopērkams”. Citas opcijas maiņa vairs nesāk no jauna jautājumus par jūsu Steam līmeni. Kamēr maināt kontu vai esat bezsaistē, veikals tiek likts mierā.
- **“Vairs nav nopērkams” jautā mazāk:** ja veikals atbildē spēli izlaiž, par to jautā vēlreiz ne agrāk kā pēc stundas, nevis ik pēc 30 sekundēm. Veikals, kas pazīst tikai dažas jūsu spēles, vairs netiek noturēts par mainītu.
- **Piezīmes paliek:** ja spēle uz īsu laiku pazūd no jūsu bibliotēkas, diena, kad tā pazuda no veikala, tiek glabāta 90 dienas.

- **Testi:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Labots – “Trofeju skapis” pildās bez sasniegumu režīma, un “Kauna kaudze” zina jūsu īsto tempu
- **“Trofeju skapis” vairs nav tukšs:** tas pazina tikai spēles, kuru sasniegumus iepriekš bija saskaitījis sasniegumu režīms. Tagad tas vaicā par katru spēli, un par nesen spēlētajām pajautā vēlreiz katrā skatīšanās reizē.
- **Arī pirmais skaitās:** spēles pirmais sasniegums un viss tikko iesāktā spēlē tagad parādās pie jaunākajiem un ziņojumos. Agrāk tas bija tikai spēlēm, kurām kāds jau bija.
- **Mazāk maldīgu trauksmju:** viena spēle, par kuru Steam neko nesaka, vairs neliek profilam izskatīties privātam. Tukša bibliotēka vairs neiztukšo skapi, un spēle ar piecdesmit sasniegumiem pie 0,0 % vairs neaizsedz pārējos savus.
- **“Apturēt visu” paliek spēkā:** opcijas maiņa jautājumus Steam vairs nesāk no jauna. Par to, kas nolasīts pirms apturēšanas, joprojām ziņo.
- **“Kauna kaudze” tur kontus atsevišķi:** ja SteamID maināt, kamēr saraksts tiek lasīts, viena konta stundas vairs nenonāk otra piezīmēs.
- **Patiesāks temps:** kas spēlēts Steam Deck vai citā datorā, tagad “Kauna kaudzē” skaitās. Jauniekļautas spēles iziešanas laiku dabū uzreiz, un laiks, ko ierakstāt, kamēr saraksts tiek lasīts, vairs nepazūd.

- **Testi:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Labots – “Atbrīvot vietu” un “Spēļu dienasgrāmata” saka to pašu, un nekas nepazūd bez jautājuma
- **Visur tās pašas īstās stundas:** “Atbrīvot vietu”, “Spēļu dienasgrāmata” un “Ko es šodien spēlēju?” idlošanu tagad atņem vienādi. Spēlei, kas idlota kopš bibliotēkas ielādes, agrāk bija par maz īsto stundu, vai arī tā izskatījās tikko spēlēta.
- **Vispirms spēlēta, vēlāk idlota:** Steam glabā tikai pēdējo datumu. “Atbrīvot vietu” tagad dienasgrāmatai pajautā, kad tiešām spēlējāt, tāpēc tāda spēle vairs netiek ieteikta kā neaiztikta.
- **Vienmēr vispirms jautājums:** abi instalēto spēļu saraksti tagad pajautā, pirms kaut ko nosūta Steam, arī tad, ja ir rezerves kopija. Nepilna saglabājumu rezerves kopija par tādu vairs neskaitās. Steam pēc tam tik un tā jautā pats.
- **“Apturēt visu” paliek spēkā:** atvērta lapa tālrunī lasīšanu vairs tūlīt nesāk no jauna. Saraksts, kas vecāks par desmit minūtēm, tiek nolasīts vēlreiz, kad to apskatāt, un bibliotēka, ko Steam pazīst ar diviem nosaukumiem, skaitās vienreiz.
- **Dienasgrāmata** atrod jūsu kontu arī tad, ja tas kļūst zināms tikai vēlāk, pārāk vecas spēlēšanas reizes atmet uzreiz un pildās pati, tiklīdz bibliotēka ir ielādēta.
- **Tālruņi:** tālrunis, kas lapu nedrīkst redzēt, tagad nevar arī nospiest tās pogas. Tas attiecas uz “Atbrīvot vietu”, “Spēļu dienasgrāmata”, saglabājumiem, ekrānuzņēmumiem, Steam līmeni, Steam pārbaudi, cenām un vēlmju sarakstu.

- **Testi:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Labots – Drošākas ekrānuzņēmumu kopijas un saudzīgāka Steam pārbaude
- **Nekad nekas netiek aizstāts:** kopija tiek uzrakstīta blakus savai vietai, salīdzināta ar oriģinālu un tikai tad saņem savu nosaukumu. Ja cita programma tajā pašā mirklī tur ieliek failu ar šo nosaukumu, paliek abi.
- **Viens slikts attēls neko neaptur:** ekrānuzņēmums, ko nevar nolasīt, vai spēle, kuras mape nepieņem failus, vairs neaizkavē citu spēļu attēlus. Pilns disks tagad tiek nosaukts kā iemesls.
- **Mape:** “Trūkstošos nokopēt vēlreiz” vispirms pārliecinās, ka mape ir sasniedzama, un tikai tad kaut ko aizmirst. Mape paša Steam mapē tiek atpazīta arī tad, ja tai ir cits nosaukums, piemēram, caur saiti.
- **Steam pārbaude jautā saudzīgi:** starp katriem diviem pieprasījumiem ir pauze. Ja Steam saka, ka ir par daudz, šī adrese 15 minūtes tiek likta mierā, pat ja pārbaudi sākat ar roku.
- **Otrais skats** vaicā tikai par apšaubāmo, nevis visu vēlreiz. Pusceļā apturēts jautājums vairs neskaitās kā “Steam kaut ko ir mainījis”.
- **“Apturēt visu”** tur Steam pārbaudi apturētu arī tad, ja tūlīt pēc tam maināt kādu tās opciju.

- **Testi:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Labots – Saglabājumi, kas paliek drošībā
- **Pārbaudīta, pirms skaitās:** katra gatava rezerves kopija tiek nolasīta vēlreiz, pirms to patur. Tukša vai bojāta vairs netiek uzskatīta par rezerves kopiju, un faili, ko nevarēja nolasīt, tiek nosaukti.
- **Atjaunots tiek viss vai nekas:** vispirms tiek pārbaudīta rezerves kopija, un jūsu saglabājumi tiek aizstāti tikai tad, kad katrs fails ir gatavs. Pilns disks vairs neatstāj pusi saglabājuma.
- **Kārtošana:** tikko izveidotā rezerves kopija paliek vienmēr, nepilnas vairs neizstumj pilnās, un divi Steam konti vienā datorā vairs neizstumj viens otra kopijas.
- **Izslēgšana un pārvietošana:** dators iemieg vai izslēdzas tikai tad, kad tikko spēlētā spēle ir dublēta, un, kamēr rezerves kopiju mape ceļo uz citu vietu, jaunās kopijas gaida.
- **“Apturēt visu”** tagad beidz arī ar roku sāktu dublēšanu, pēc spēles, pie kuras tā ir. Apturēta Steam līmeņa apskate pēc pusminūtes vairs nesākas no jauna.
- **Vēlmes cenas:** par dāvinātām spēlēm tiek ziņots, vēlme, kas iestatīta pirms pirmās cenas, patur savu vērtību, un pēc valsts maiņas par piedāvājumiem atkal uzzināt. Gari vēlmju saraksti dabū zemāko cenu katrai spēlei.
- **Steam līmenis:** ja Steam vietnē ir pierakstījies cits konts, tā kārtis vairs netiek sajauktas ar jūsu līmeni.

- **Testi:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Labots – Apturēts paliek apturēts
- **Kāršu sargs:** spēles, ko apturējāt ar roku vai ar “Apturēt visu”, tagad tiešām atpūšas, līdz parādās jaunas kārtis. Agrāk sargs tās varēja tūlīt sākt no jauna.
- **“Apturēt visu” un iziešana** tagad beidz arī zaudēto 100 % pārbaudi un samaksāto cenu lasīšanu. Pārtraukta apskate vēlāk tiek atgūta, nevis skaitās veikta, un ziņojums par atdošanas termiņu vairs nepazūd.
- **Steam konta maiņa:** viena konta samaksātās cenas un atlikušās kārtis vairs neparādās otrā, un jūsu statuss draugiem tiek atlikts, pirms Steam aizveras.
- **Atdošanas aizsardzība:** ja kāršu sargs turpina pēc konta maiņas, tas joprojām liek mierā spēles, ko varat atdot.
- **Godīgs ziņojums:** ja kāršu sargs spēles izlaida, tas vairs nesaka, ka visas kārtis ir savāktas.

- **Testi:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Labots – Pārdošana vairs netiek pārtraukta
- **Inventāra pārdošana:** kamēr jūsu lietas tiek izliktas, dators paliek ieslēgts, atjauninājumi gaida un iziešana vispirms pajautā. Pirms maināt Steam kontu, pārdošana tiek kārtīgi pabeigta.
- **Pārdošanas atlikušais laiks:** tas stāv, kamēr pārdošanu pauzējat vai vispirms jāapstiprina piedāvājumi. Agrāk tas skrēja tālāk.
- **Paslēptās spēles neparādās ziņojumos:** jaunumi un zaudētie 100 % tās vairs nenosauc, un skaitļi uz pogām sakrīt ar sarakstiem.
- **Draugu sasniegumi:** draugi, kas slēpj savas stundas, atkal tiek nolasīti pilnībā, tāpēc jauni sasniegumi parādās. Tukša Steam atbilde vairs neskaitās kā “nav sasniegumu”.
- **Jaunumi:** vecu ierakstu var atkal atzīmēt kā nelasītu, arī starp tūkstošiem ierakstu.

- **Testi:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Labots – Izmaiņu žurnāls atkal rāda īstos tekstus
- **Pēc pārejas no vecas 5.x:** izmaiņu žurnāla logs rādīja tekstus vecākām versijām, kurām kādreiz bija tas pats numurs. Programma tagad tādus pārpalikumus pamana pati un ielādē īstos tekstus. Arī automātiskie atjauninājumi pārpalikušas piezīmes dēļ vairs nepaliek izslēgti.
- **Norāde, ka teksts ir angliski,** tagad parādās tikai versijām, kurās kaut kas tiešām ir angliski.
- **Jauna poga “Dzēst un izveidot no jauna”** zem versiju saraksta: tā izdzēš tikai saglabātos izmaiņu žurnāla tekstus un ielādē tos vēlreiz. Iestatījumi un spēles laiki netiek aiztikti, un bez interneta vecie teksti paliek.
- **Testi:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Pievienots – Pārlūka paplašinājums: cena un zemākā cena veikala lapās
- **Cena un zemākā cena:** spēles, kuras jums vēl nav, veikala lapā lodziņš rāda šodienas cenu, visu laiku zemāko cenu ar tās dienu un to, cik tālu tās ir viena no otras. Pie zemākās cenas tas kļūst zaļš. Tam programmas cenu iestatījumos vajag jūsu bezmaksas IsThereAnyDeal atslēgu.
- **Bez atslēgas:** lodziņš rāda zemāko cenu, ko redzējusi pati programma, un kopš kura laika tā vēro. Tas neapgalvo, ka tā būtu visu laiku zemākā.
- **Pielāgojams:** izslēdziet to programmā vai paplašinājumā, rādiet arī spēlēm, kas jums ir, un izvēlieties, cik tuvu zemākajai cenai lodziņš kļūst zaļš.
- **Valūtas:** cenas zlotos, frankos, Kanādas dolāros un daudzās citās valūtās tagad tiek atpazītas, nevis noturētas par eiro vai ASV dolāriem.
- **Testi:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Labots – Spēles laika plāni vairs neiestrēgst
- **Bloki ar “kā norādīts spēlēšanas sarakstā”:** ja spēlēšanas saraksta mērķis bija cena stundā vai spēles iziešana, bloks gaidīja mūžīgi un nekas nesākās. Tagad tas darbojas, un iestatījumi rāda atbilstošās opcijas.
- **Jauns mērķis attiecas uz katru spēli:** kad palielināja stundas, nomainīja plānu vai meta kauliņus vēlreiz, spēles, kas jau bija cauri, palika “Gatavs”. Tagad tās turpina līdz jaunajam mērķim.
- **Vecākas tālruņa lietotnes un komandrinda:** stundu maiņa maina tikai stundas. Agrāk tā varēja bloku pārvērst cita veida blokā.
- **Bez loga (serveris):** plāns no tālruņa, kura mērķis ir cena, tagad savas cenas ielādē uzreiz.
- **Panākšanas kalkulators:** tiek pieņemtas Steam saites, kurās ir “=”.

- **Testi:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Drošība – Drošības atradumi pārbaudīti un robi aizvērti
- **Mapes (Linux):** relatīvs ceļš mainīgajā `XDG_CONFIG_HOME` vai `XDG_DATA_HOME` tagad tiek ignorēts, kā prasa standarts. Agrāk iestatījumi un atslēga varēja nonākt mapē, no kuras programma palaista.
- **Ceļi no ārpuses:** mapes no sistēmas mainīgajiem, Steam mape un Steam bibliotēka tagad iziet vienu kopīgu pārbaudi, kas pieņem tikai pilnus ceļus. Jūsu dati paliek, kur ir.
- **Pierakstīšanās pārlūks (Linux, macOS):** pirms pierakstīšanās tiek aizvērts tikai šīs programmas pārpalicis pierakstīšanās pārlūks. Agrāk varēja trāpīt arī citai programmai ar līdzīgu ceļu komandā.
- **AppImage:** komandrinda sevi palaiž vēlreiz tikai no īsta `.AppImage` faila.
- **Steam Deck spraudnis:** aizvērti divi ziņoti robi būvēšanas rīkā. Pats spraudnis nav mainīts.

- **Testi:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Pievienots – Vienāda lieluma saraksti katrā režīmā un tikai veselas rindas
- **Viens lielums:** spēles laika, sasniegumu un bezmaksas pakotņu sarakstiem tagad ir tieši vienāds augstums, tāpēc pārslēdzot nekas nelec. Ja gribat, tas attiecas uz visām lapām ar lielu sarakstu.
- **Tālummaiņa, kas nofiksējas:** katrs solis rāda tieši par vienu rindu vairāk vai mazāk, un rindas aizpilda sarakstu. Neviena rinda apakšā vairs netiek pārgriezta uz pusēm, lai kāds būtu loga lielums.
- **Rinda pēc rindas:** ritināšana vienmēr apstājas pie veselas rindas, tagad arī pēc ritjoslas vilkšanas. Arī saraksta beigās ir vesela rinda.
- **Iestatāms vienā vietā:** *Iestatījumi → Izskats → Sarakstu lielums un veselas rindas*. Turpat izvēlaties noteiktu rindu skaitu visiem režīmiem, rindas vienam tālummaiņas solim un rindas vienam ritenīša solim.
- **Testi:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Mainīts – Rangu mednieks: vietas un stundas vienā sarakstā, un skaitļu kartītes augšā
- **Viens saraksts divu vietā:** nākamās vietas un stundu mērķi ir vienā sarakstā, sakārtoti pēc stundām. Katra rinda vietu un stundas rāda blakus. Mērķim, piemēram, 20 000 h, redzat arī, uz kuru vietu tas ved (≈ = aplēsts).
- **Vieglāk izlasīt šķērsām:** katra otrā rinda ir iekrāsota, un rinda zem peles izceļas. *Iestatījumi → Rangu mednieks → Iekrāsot vietu un mērķu sarakstu* piedāvā rindas, kolonnas, abas vai nevienu.
- **Vispirms pārskats:** kartītes ar nosaukumiem, kopējo spēles laiku, konta vērtību un sasniegumiem tagad ir virs rangu mednieka. To var izslēgt (*Rādīt skaitļu kartītes virs rangu mednieka*).
- **Labāka aplēse:** straujš vai lēns kāpums vairs nekropļo vietas tuvu labāko 100 robežai, un katra rinda lieto virs saraksta redzamo tempu.
- **Testi:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Pievienots – Iestatīšanas palīgs: soli pa solim cauri svarīgākajiem iestatījumiem
- **Pirmajā startā** tas uzdod pa vienam jautājumam deviņos īsos soļos: valoda, Steam konts, spēles laiks, izskats, tālrunis, MI, attēli un tas, ko dara loga aizvēršana. Labi ieteikumi jau ir izvēlēti vai atzīmēti ar “ieteicams”.
- **Nekas nav obligāts:** “Izlaist” to aizver jebkurā laikā, un visu vēlāk var mainīt iestatījumos. Tie, kas programmu jau lieto, netiek traucēti. To vienmēr atradīsiet iestatījumu grupā “Vispārīgi”.
- **Arābu valoda:** izvēļu aplīši tagad ir labajā pusē, un to teksts vairs netiek nogriezts.
- **Testi:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Mainīts – Tālvadība no tālruņa: viss vienā skaidrā lapā ar vienu QR kodu
- **Trīs soļi no augšas uz leju:** ieslēdziet, izvēlieties, kur tālruni lietosiet, savienojiet to. Savienotie tālruņi ir tūlīt zem tā. Viss retāk vajadzīgais ir sakārtots sadaļā “Papildu”.
- **“Tikai mājās” vai “Mājās un ceļā”:** Cloudflare vairs nav otra pasaule blakus jūsu Wi-Fi, tas nāk papildus. Mājās viss joprojām iet pa Wi-Fi.
- **Viens QR kods divu vietā:** lapa vienmēr rāda to, kas der jūsu izvēlei. Ar “Mājās un ceļā” to noskenējat vienreiz, pēc tam tālrunis starp Wi-Fi un pastkasti pārslēdzas pats.

## [2.8.8] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Mainīts – Rangu mednieks: vienkāršas atpakaļskaitīšanas, otrs mērķis un kopsumma dienās
- **Atpakaļskaitīšana bez flīzēm:** laiks līdz nākamajam mērķim tagad rakstīts kā kopējais spēles laiks, vienā vienkāršā rindā: 3 dienas · 21 h · 47 min · 49 s. Viss laukums ir kompaktāks.
- **Divi mērķi reizē:** blakus nākamajam mērķim otra atpakaļskaitīšana iet līdz tālam mērķim, 100 000 stundām, ja to nemaināt (*Iestatījumi → Rangu mednieks → Blakus otrs mērķis, stundās*, 0 = izslēgts). Šaurā logā abi ir viens zem otra.
- **Kopsumma dienās:** zem kopējā spēles laika lasāt “= 730,4 dienas kopā”. Tas ir tas pats laiks, tikai pārrēķināts, nekas nav jāskaita klāt. Ja gribat, tas tiek sadalīts dienās, stundās, minūtēs un sekundēs vai izslēgts (*Zem kopējā spēles laika pārrēķināt to dienās*).
- **Testi:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Pievienots – Pārlūka paplašinājums, kas Steam lapās rāda, cik tālu spēle šeit ir
- **Lodziņš spēles lapā:** veikalā, kopienā un pie kolekcijas kārtīm redzat stundas, mērķi, sasniegumus un to, vai spēle darbojas. Viens klikšķis to sāk vai aptur. Ja tā ir jūsu bezmaksas sarakstā, lodziņš to pasaka.
- **Mazas zīmītes uz attēliem:** meklēšanā, sarakstos un sākumlapā katra jūsu bibliotēkas spēle nes savas stundas. ▶ = darbojas, ✓ = mērķis sasniegts.
- **Ikona pārlūkā:** tā rāda, cik spēļu darbojas. Noklikšķiniet, lai tās redzētu, apturētu pa vienai un sāktu vai apturētu spēles laiku.
- **Kā to dabūt:** Iestatījumi → Pārlūka paplašinājums → “Iestatīt paplašinājumu” rāda trīs soļus. Tas darbojas pārlūkos Chrome, Edge, Brave, Opera, Vivaldi un Firefox. Pārlūku veikalos paplašinājuma vēl nav, tāpēc to ielādējat no mapes; pēc programmas atjaunināšanas tas atjaunojas pats. Firefox to aizmirst, kad aizveras.
- **Privāts:** tas runā tikai ar programmu tajā pašā datorā, ar savu atslēgu. Tas neredz ne paroles, ne jūsu Steam pierakstīšanos un nevar atbloķēt sasniegumus. Ja gribat, tas drīkst tikai skatīties.
- **Testi:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Labots – Instalētājs vairs nepadodas programmas dēļ, kas jau beigusies
- **Pārpalikumi instalētāju neaptur:** dažreiz Windows beigušos programmu patur savā sarakstā līdz nākamajai restartēšanai. Instalētājs mēģināja to aizvērt, nevarēja un apstājās, neko nemainījis. Tagad tas pamana, ka programma ir beigusies, un turpina.
- **Neizdevies tā arī izskatās:** pēdējā lapa tagad rāda krustiņu, raksta “Neizdevās”, nevis “Gatavs”, nosauc iemeslu un to, ko darīt.
- **Īsāki failu nosaukumi:** lejupielāžu nosaukumos vairs nav “Python-Tkinter”. To patur tikai divi atjauninājumu faili, jo vecākas versijas to meklē. Laidienu lapa tos rāda bez tā.
- **Jaunas instalācijas** nonāk mapē “Steam Idle Automation”. Esošās paliek, kur ir.
- **Testi:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Labots – Viens ieraksts Windows uzdevumjoslā un izvēlnē “Sākt”
- **Vairs nekādu pārpalikumu uzdevumjoslas iestatījumos:** ieraksti, piemēram, “SteamIdleAutomation.exe.sia-old7”, tiek noņemti. Tie radās no vecā loga atjauninājumiem. Citu programmu ieraksti netiek aiztikti.
- **Ikona paliek ieslēgta:** ja to ieslēdzāt uzdevumjoslas iestatījumos un Windows to aizmirst, programma to ieslēdz atkal. Ja izslēdzat, tā paliek izslēgta. Jauns iestatījums: “Uzturēt ikonu ieslēgtu uzdevumjoslas iestatījumos”.
- **Viens īsceļš ar nosaukumu “Steam Idle Automation”:** izvēlnē “Sākt”, darbvirsmā un Windows instalēto programmu sarakstā vairs nav “Python/Tkinter”. Instalētās kopijas pārdēvējas pašas. Atinstalē caur instalēto programmu sarakstu.
- **Testi:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Labots – Pašiznīcināšanās režīms Mac datorā
- **Mac atmiņa ir atpakaļ:** sarkanais brīdinājums un žurnāls tagad arī Mac datorā rāda brīvo un kopējo atmiņu un procesora slodzi. Agrāk tur bija tikai svītriņa, un robeža “Avārijas bremze” nekad nenostrādāja.
- **Pēc avārijas:** programma tagad arī Mac datorā pamana, vai restartējās viss dators vai nobruka tikai programma.
- **Testi:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Pievienots – Steam Replay gada pārskatā
- **Sestā lapa, “Steam Replay”:** gada pārskats tagad rāda arī to, ko saskaitīja pats Steam: stundas, spēles, sasniegumus, dienas pēc kārtas, stundas mēnesī un visvairāk spēlētās spēles, blakus tam, ko pierakstīja programma.
- **Nekas nav aplēsts:** Steam skaita no 1. janvāra līdz 14. decembrim visās jūsu ierīcēs, programma tikai to, ko sāka šajā datorā. Lapa to pasaka. Ja Steam skaitļus nedod, tā pasaka, kāpēc, un poga atver Replay paša Steam lapā.
- **Godīga piezīme:** lasīšana pārbaudīta ar īstiem publiskiem Replay. Privātam Replay vajag jūsu Steam pierakstīšanos vai Web API atslēgu; tas līdz šim pārbaudīts tikai ar simulētu Steam.
- **Testi:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Labots – Nepareizi virsraksti iestatījumos
- **Īstie nosaukumi ir atpakaļ:** “Savienotie tālruņi” saucās “Cenu vēsture”, un “Steam pierakstīšanās ar tālruni” saucās “Spēlēšanas saraksti”, katrs ar nepareizu paskaidrojumu. Divas programmas daļas vienu iekšējo nosaukumu bija lietojušas dažādiem tekstiem.
- **Vairs nevar atkārtoties:** jauns tests atrod iekšējos nosaukumus, kas lietoti divreiz.
- **Pašiznīcināšanās režīms:** kad aizverat sarkano brīdinājumu, tā starta atslēga tiek izmesta uzreiz. Līdz šim tā turējās, līdz logs bija izgaisis.
- **Testi:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Pievienots – Mainiet liekās kolekcijas kārtis ar draugiem
- **“Kāršu maiņa” inventārā:** programma jūsu liekās kārtis salīdzina ar draugu publiskajiem inventāriem un uzskaita maiņas viens pret vienu, vienmēr tā pati spēle un tas pats veids. Citus cilvēkus var pievienot ar viņu apmaiņas saiti.
- **Tā tikai skatās:** programma nekad nesūta, nepieņem un neapstiprina piedāvājumu. Tā rāda precīzu sarakstu un pārlūkā atver Steam apmaiņas lapu; piedāvājumu saliekat, nosūtāt un apstiprināt pats. Ziņa sarakstei ir gatava kopēšanai.
- **“Mainīt kārtis” iestatījumos:** ko katrs no jums drīkst saņemt, cik eksemplāru paliek, spīdīgās kārtis, pabeigtas nozīmītes, cenas robeža, izlaistas spēles un pauze starp diviem inventāriem. Šaurā logā inventārs tagad rāda sarakstu, nevis nogrieztas cilnes.
- **Testi:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Labots – Reta avārija, logam atveroties vai aizveroties
- **Atmiņa vienmēr tiek sakārtota īstajā vietā:** kopš 2.2.8, kamēr logs ir atvērts, atmiņu kārto tikai tas pavediens, kas zīmē logu. Startā un aizveroties to vēl varēja darīt cits pavediens un izjaukt logu, kas nav viņa. Tagad noteikums ir spēkā no pirmā loga līdz pašām beigām.
- **Kāpēc tas svarīgi atjauninājumiem:** kamēr vecā versija aizveras, tā visu nodod jaunajai. Avārija tajā mirklī varēja nodošanu apturēt.
- **Testi:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Pievienots – Novērojumu saraksts ar cenas signālu Steam tirgum
- **“Novērojumu saraksts” inventārā:** ielieciet tajā priekšmetus ar labo klikšķi, no sava inventāra vai visa tirgus, vai ar tirgus lapas saiti. Katram izvēlaties zemāko un augstāko vēlmes cenu, kāpumu vai kritumu procentos, laika posmu un savu intervālu.
- **Tas tikai pasaka:** signāls nekad neko nepērk un nepārdod un Steam vaicā bez jūsu pierakstīšanās. Tas signalizē vienreiz, ir gatavs atkal, kad cena atgriezusies, un atnāk datorā un tālrunī. Klusajās stundās tas gaida, līdz tās beidzas.
- **“Cenas signāls” iestatījumos:** cik bieži tas pārbauda, kura cena skaitās, cik pārbaužu pēc kārtas vajag, atgādinājumi, klusās stundas un pauze starp diviem jautājumiem. Lielā slodzē tas palēninās pats.
- **Testi:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Sasniegumu kopas ar mērķiem
- **Cilne “Kopas”:** labais klikšķis uz spēles → sasniegumi → “Kopas”. Katrs atjauninājums, DLC vai klase, ko Steam uzskaita kā kopu, dabū savu rindu ar joslu, to, kas vēl priekšā, un to, kas nav sasniedzams.
- **Mērķis katrai kopai:** 50 %, parasts skaitlis vai 0, lai kopu liktu mierā. Poga kopas logā atbloķē tieši tik daudz, pēc noklusējuma vispirms biežākos.
- **Izpilde pie tā turas:** kad katra kopa ir pie sava mērķa, spēle tiek atķeksēta un tās vietu dabū nākamā. Jauns mērķis to atver vēlreiz.
- **Arī ar roku:** trūkstoša DLC sasniegumi un arhivētie ir atzīmēti ar 🧩 un tiek izlaisti, kad atbloķējat pats, tāpat kā to jau darīja izpilde.
- **Godīgs rezultāts:** pēc saglabāšanas programma paskatās vēlreiz un pasaka, cik sasniegumu Steam izlaida, noraidīja vai paņēma atpakaļ.
- **Testi:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Pievienots – Saglabājumi spēlēm, kas nav no Steam, drošāki reģistra saglabājumi
- **Spēles ārpus Steam:** cilne *Saglabājumi* tagad atrod arī saglabājumus spēlēm, ko pats pievienojāt Steam, un spēlēm mapēs, ko nosaucat. Tā tās uzmeklē Ludusavi datubāzē (ap 2700 spēļu, kuru Steam nav, un tās, kas ir arī citur).
- **Savas spēles:** visam, ko nepazīst neviens saraksts, ievadiet nosaukumu un izvēlieties mapes vai failus. Dublēšana un atjaunošana darbojas kā jebkurai citai spēlei. Veseli diski un tādas mapes kā Dokumenti tiek noraidītas.
- **Reģistra saglabājumi atjaunoti droši:** pirms atjaunošanas tagad tiek dublētas arī pašreizējās reģistra atslēgas, un jautājums tās uzskaita. Tiek rakstītas tikai atslēgas, ko datubāze piešķir šai spēlei; viss pārējais no rezerves kopijas paliek ārpusē. Ja kāda kopijas daļa ir bojāta, netiek mainīts nekas.
- **Vairs nekādu pusvērtību:** Unity spēles dažus skaitļus glabā neparastā veidā, ko rezerves kopijas agrāk pārgrieza uz pusēm. Tagad tie tiek paturēti baits baitā. Jaunas opcijas: arī visu lietotāju atslēgas, paturēt jaunākas vērtības vai atjaunot precīzi, lieluma ierobežojums. Reģistra saglabājumi spēlēm, kas sistēmā Linux darbojas ar Proton, vēl nav iekļauti.
- **Testi:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Labots – Logs stāvēja, kaut gan aizņemts bija tikai fons
- **Bezmaksas pakotnes:** lapa garo Steam pakotņu sarakstu atkal un atkal lasīja pašā logā. Tagad tas notiek fonā un tikai tad, kad Steam sarakstu ir mainījis.
- **Inventārs un statistika:** cenas pēc maksas atskaitīšanas tiek rēķinātas reizi katrai cenai, nevis katrai rindai. Statistika tiek skaitīta blakus logam.
- **Atjauninājuma laikā nepazūd neviena spēle:** ja Windows vai tīrīšanas rīks bija iztukšojis pagaidu mapi, atsevišķas spēles jaunajai versijai nodot nevarēja. Tagad mape vienkārši tiek izveidota vēlreiz.
- **Žurnāls nosauc vainīgo:** ja logs neatbild ilgāk par 1,5 sekundēm, žurnāls pieraksta arī to, kura cita programmas daļa bija aizņemta.
- **Testi:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Labots – “vēl nav ielādēti 19”, kaut gan viss bija klāt
- **Saskaitīts pareizi:** pakotnes no tiešraides un bezmaksas DLC bija sarakstā, bet ne skaitlī *Ielādēti*. Tāpēc lapa prasīja pakotnes, ko nevarēja ielādēt neviens klikšķis. Tagad skaitās viss, kas ir sarakstā, un kaut kā trūkst tikai tad, kad meklēšana tiešām nav pabeigta.
- **Poga, kas ielādē visu, atbild:** kamēr pakotnes tika pievienotas vai programma gaidīja Steam, klikšķis uz tās nerādīja pilnīgi neko. Tagad rezultātu pasaka īss ziņojums.
- **Testi:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Jaunums – Katra spēle atved līdzi savus bezmaksas DLC
- **Vispirms spēle, DLC tūlīt aiz tās:** katru reizi, kad spēle tiek pievienota, programma pajautā Steam, kuri tās DLC ir bez maksas, un ieliek tos rindā nākamos. Tā pamatspēle jau ir klāt, un “vajag pamatspēli” ar tiem vairs nenotiek.
- **Spēles, kas jums jau ir:** tās tiek izietas fonā un pēc 14 dienām vēlreiz. Atrastais ir sarakstā ar savu sasniegumu skaitu. Kas maksā naudu, tiek atmests.
- **Bez maksas, bet tikai caur Steam:** dažiem bezmaksas DLC tīmeklī pakotnes nav, tāpēc tos var pievienot tikai pats Steam. Saraksts tos tur sadaļā *Izlaistās*, labais klikšķis tos atver programmā Steam, un pēc pieprasījuma programma to dara pati.
- **Jūsu izvēle:** deviņas opcijas jaunajā lodziņā *Jūsu spēļu bezmaksas DLC*: kuras spēles, kas nonāk priekšā, ko pievienot bez *Sākt*, ziņojumi un cik bieži paskatīties vēlreiz.
- **Testi:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Labots – Iestrēdzis pie 244 no 1001: pārējais pieder DLC
- **Izpilde iet tālāk:** Steam neatbloķē sasniegumus no DLC, kura jūsu kontā nav, bet programma tik un tā klauvēja pie katra. Tagad tā vispirms pajautā Steam, tos izlaiž, spēli atķeksē, kad viss pārējais ir izdarīts, un vietu atdod nākamajai. Izlaisti tiek arī sasniegumi, ko izstrādātājs arhivējis.
- **“Trūkstošie DLC”:** poga virs sasniegumu saraksta rāda katru tādu DLC ar tā spēli, sasniegumu skaitu un cenu. Bezmaksas DLC ar vienu klikšķi atveras programmā Steam; programma pati nekad neko nepērk un nepievieno.
- **Atgriežas pati:** kad DLC ir kontā, 10 minūtes pēc tam, kad to atvērāt programmā Steam, vai pēc 7 dienām, spēle atkal ir atvērta. To visu var pielāgot vai izslēgt.
- **Pēc noraidījuma nav pauzes:** ja Steam sasniegumu noraida, programma pirms nākamā vairs negaida.
- **Testi:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Pievienots – Visa tirgus cenu vēsture
- **“Visa tirgus cenu vēsture” (pēc noklusējuma izslēgta):** ielādē, cik katrs no ap 460 000 priekšmetiem ir maksājis, kopš tas pastāv: vispirms jūsu priekšmeti, lēnām un bez jūsu pierakstīšanās. Tas aizņem apmēram sešas līdz septiņas nedēļas darbības laika un ap pusgigabaitu; programma abus izrēķina pirms sākuma. Tā turpina pēc katras restartēšanas, to var pauzēt, un tā gaida, kamēr ielādējas jūsu inventārs vai tirgus saraksts. Apjoms, secība, laika posms, temps un lielums ir opcijas.
- **“Cik bieži atjaunināt”:** jūsu priekšmetiem (katru dienu) un visam tirgum (ik pēc 7 dienām, agrāk 30) tagad katram ir savs intervāls, no katras dienas līdz reizei gadā vai tikai ar roku. Pirms viss tirgus tiek ielādēts katru dienu, programma jūs brīdina ar skaitļiem: ap 14 GB lejupielādes mēnesī.
- **Ielādēts vienreiz, turpināts bez maksas:** pēc tam katra tirgus saraksta atjaunināšana pievieno jauno cenu. Tirgus skatā ir 30 dienu kolonna, un diagramma atveras, vairs nevaicājot Steam.
- **Testi:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Mainīts – Visi kešatmiņas iestatījumi vienā vietā
- **Viss sadaļā Iestatījumi → “Kešatmiņa un Steam katalogs”:** opcijas inventāram, vēsturei, tirgus cenām, spēļu komplektiem, ProtonDB, iziešanas laikam, sasniegumu rādītājiem, ģimenei, līderu sarakstiem, pingiem un attēliem bija izkaisītas pa citām lapām un logiem. Tās ir pārvākušās šurp, sakārtotas pa tēmām; visas jūsu vērtības palika, kā bija.
- **Ātri atrodams:** pogas augšā aizlec uz katru tēmu. Iestatījumu meklēšana atrod arī jūsu priekšmetu vēsturi, un rezultāts ved tieši uz tās vietu.
- **Vēsturi vieglāk ielādēt:** blakus tās opcijām ir pogas, kas to atver, nolasa inventāru tagad un ielādē cenu vēsturi. Vecajās vietās paliek poga, kas ved uz kešatmiņas iestatījumiem.
- **Testi:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Labots – Sastingšana, kamēr ielādējas inventārs
- **Vairs nestāv uz vietas:** ar lielu inventāru logs varēja apstāties uz sekundēm, atkal un atkal, kamēr ielādējās cenas vai cenu vēsture. Mūsu mērījumā ar 1137 rindām saraksta aizpildīšana tagad ir ap 14 reizēm ātrāka, un nekas netiek rēķināts, kamēr ir atvērta cita lapa.
- **Steam tirgus pasaka, kāpēc gaida:** tas pauzē, kamēr Steam vaicā jūsu inventārs, bet rādīja tikai “Steam tiek vaicāts, kurām spēlēm ir tirgus …”. Tagad tas pasaka, ka gaida un ka nekas nav pazudis.
- **Pēc restartēšanas uzreiz tālāk:** tas tūlīt turpina saglabātajā vietā, neprasot spēļu sarakstu vēlreiz.
- **Testi:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Skaidrāki iestatījumi:** automātiskā visa ielāde vēlreiz tagad saucas “Atjaunināt automātiski” gan Steam tirgum, gan komplektiem. Atjaunināšana tur neko nedzēš. Arī teksti ar nepareizu vienskaitli ir vēsture. Tirgus kartīte pasaka arī, kuru spēli tā lasa: tā sāk ar pašu Steam.
- **Testi:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Pievienots – Inventāra dienasgrāmata
- **Katram priekšmetam ir vēsture (pēc noklusējuma izslēgta):** kad tā ir ieslēgta, katrā inventāra nolasīšanā ar datumu un laiku tiek pierakstīts, kas ir jauns, pazudis, kā kļuvis vairāk, mazāk, dārgāks vai lētāks. Spēle, kuras inventāru Steam neizsniedz, neskaitās pazudusi. Laiku pirms ieslēgšanas atgūt nevar.
- **“Vēsture”:** jauns skats uzskaita visas izmaiņas; “Kas bija kādā dienā” rāda, kas jums bija jebkurā dienā un cik tas tad bija vērts. Ar labo klikšķi uz priekšmeta izvēlieties “Skaits un cena laika gaitā”, un redzēsiet tā diagrammu, sarakstu un CSV eksportu.
- **Cik ilgi, izvēlaties jūs:** 3, 7, 14 vai 30 dienas, 3 vai 6 mēneši, 1 gads, viss vai savs dienu skaits; visiem priekšmetiem vai vienam. Īsāks laiks pajautā, pirms izdzēš vecākus ierakstus. Inventāru var nolasīt automātiski ik pēc 24 stundām, lai neviena diena netiktu izlaista.
- **Cenu un vērtības diagrammas** tagad piedāvā arī 3, 7 un 14 dienas un 6 mēnešus.

### Labots – Reta avārija
- **Sastinguma meklēšana varēja izraisīt avāriju:** kopš v2.3.9 žurnāls pieraksta, kur logs iestrēga. Skatīšanās tur varēja pusuzzīmētu loga daļu noturēt dzīvu par ilgu, un programma varēja nobrukt. Tagad tā tikai lasa līdzi.
- **Testi:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Labots – Logs gaidīja kešatmiņu
- **Izmaiņu žurnāls bez pauzes:** tas visu laiku bija kešatmiņā, bet, lai to atvērtu, bija jāgaida, līdz cita programmas daļa pabeidz saglabāt lielu sarakstu, un neilgi pēc starta tas varēja ilgt sekundes. Tagad tas tiek lasīts blakus logam.
- **Lasīšana vairs nestāv rindā aiz saglabāšanas:** tas attiecas uz katru sarakstu kešatmiņā, piemēram, cenām, pakotnēm un bibliotēku.
- **Žurnāls pasaka, kur iestrēga:** ja logs neatbild ilgāk par 1,5 sekundēm, žurnāls pieraksta, ko tas darīja.
- **Testi:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Pievienots – Inventārs atceras visu
- **Saturs un cenas paliek:** lapa “Inventārs” atveras uzreiz ar pēdējo zināmo, arī bezsaistē vai bez pierakstīšanās. Vecas cenas kļūst pelēkas, nevis pazūd. Nekas nekad netiek pārdots par vecu cenu; vispirms Steam tiek pajautāts vēlreiz.
- **“Cenu vēsture”:** labais klikšķis uz priekšmeta rāda tā diagrammu ar pārdotajiem gabaliem, 30 dienu tendences kolonnu un eksportu CSV formātā. “Vērtība laika gaitā” rāda, cik jūsu inventārs bija vērts dienu pēc dienas.
- **“Viss tirgus” (pēc noklusējuma izslēgts):** ieliek kešatmiņā ap 460 000 priekšmetu ar cenu un piedāvājumiem un padara tos meklējamus. Tas jautā lēnām un bez jūsu pierakstīšanās, atceras savu vietu, un to var pauzēt. Visas robežas ir opcijas.
- **Testi:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Labots – Atrasts ikdienas lietošanas žurnālā
- **Aizņemts fails vairs neskaitās bojāts:** kad vīrusu skeneris vai sinhronizācijas programma iestatījumu failu brīdi turēja, programma atgriezās pie vecākas rezerves kopijas. Tagad tā nedaudz pagaida un failu nolasa vēlreiz.
- **Spēles, ko Steam noraida:** bez licences jūsu kontā tās katrā izpildē neizdevās kā kļūda. Ja Steam spēli noraida divreiz, kaut gan ir tiešsaistē, to tagad kādu laiku izlaiž un vēlāk pajautā vēlreiz.
- **Inventārs un tirgus:** ja Steam kopiena nepazīst jūsu pierakstīšanos, inventāra lapa tagad rāda pogu, kas uz to aizved. Programma arī vairs atkal un atkal negaida līdz 20 sekundēm.
- **Pasākumu palīgs:** pēc rindas pēdējās spēles tas dod Steam brīdi pievienot izpārdošanas priekšmetu, pirms tajā dienā apstājas.
- **Testi:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Mainīts – Tikai viens logs
- **Klasiskā loga vairs nav:** tas tika zīmēts ar Tkinter, kas raustījās. Kas to lietoja, pēc atjaunināšanas, neko nedarot, dabū jauno logu (Qt); iestatījumi un darbojošās spēles paliek. Atpakaļ var tikt ar vecākajām versijām atjaunināšanas logā vai ar atvadu laidienu.
- **Tagad arī jaunajā logā:** poga bezmaksas IsThereAnyDeal atslēgai, “32/32 pilns” augšā, norāde, ja API atslēgai ir nepareizs garums, ziņojums, ja saglabāšana neizdodas, un vairāk rindu žurnālā.
- **Reta avārija tūlīt pēc starta:** atmiņa tagad tiek sakārtota tikai pavedienā, kas zīmē logu, un nekad zīmēšanas vidū. Tas bija visticamākais iemesls.
- **Testi:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Labots – Paku meklēšana
- **Vecās pakas pazūd:** kad pakotņu katalogs pirmo reizi bija pilns, paku meklēšana varēja turpināt rādīt novecojušas pakas. Tagad tās pazūd uzreiz.
- **Testi:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Labots
- **Iestatījumi jaunajā logā:** opcijas zem salocīta bloka *Papildu* pazuda kopā ar to, piemēram, kešatmiņas tabula. Tās atkal ir redzamas.

- **Testi:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Pievienots – Filtrējiet spēles laika sarakstu
- **Cilnes virs spēles laika saraksta:** *Visas*, *Atlikušie*, *Gatavs* un *Izlaistās*, katra ar savu spēļu skaitu, tāpat kā pie sasniegumiem un bezmaksas pakotnēm. Klasiskajā un jaunajā logā.
- **Vienmēr tiešraidē:** spēle, kas sasniedz mērķi, pati pāriet no atlikušajām pie gatavajām. Izvēlētā secība paliek, un spēles laiks un sasniegumi katrs atceras savu cilni.
- **Testi:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Pievienots – Datora apgaismojums loga krāsās
- **Piedalās tastatūra, pele, ventilatori un atmiņa:** tie rāda tās pašas kustīgās krāsas kā loga skrejošā gaisma, vienā solī ar to. Lēna komēta slīd no lampiņas uz lampiņu, nevis lec.
- **Divi ceļi, nekas nav jāinstalē:** caur OpenRGB, ja to jau lietojat (tur ieslēdziet “SDK Server”), citādi caur Windows Dynamic Lighting, kas darbojas tikai tad, kad logs ir priekšā.
- **Vecais apgaismojums atgriežas:** kad to izslēdzat, kad programma aizveras, un pēc avārijas nākamajā startā. Krāsas nekad netiek ierakstītas ierīču atmiņā.
- **Pēc noklusējuma izslēgts, ar daudzām opcijām:** efekts, krāsas, virziens, ātrums, spilgtums, viena gaisma caur visām ierīcēm vai pilns aplis katrā, tikai kamēr darbojas spēles, un ķeksītis katrai ierīcei. Abos logos.
- Eksperimentāli: vēl nav pārbaudīts ar īstām RGB ierīcēm. Vai tas jums darbojas vai ne, lūdzu, pastāstiet mums GitHub pieteikumā.
- **Testi:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Uzlabots – Jaunais logs darbojas plūstoši
- **Dizaini un lapas:** jauns dizains vairs nesasaldē logu. Redzamais mainās uzreiz, pārējais seko. Lapas un izvēlnes atveras bez lēnas animācijas, un lielas iestatījumu grupas uzbūvējas pamazām.
- **Skrejošā gaisma:** lēna komēta tagad slīd vienmērīgi, nevis rāvieniem.
- **Saraksti:** visas darbojošās spēles ir zaļas. Klikšķis tukšā vietā noņem atzīmi, un atzīme paliek pie savas spēles, kad saraksts kļūst īsāks vai garāks. Enter atver atzīmēto spēli, spēles izvēlne pasaka, ja trūkst licences, un AppID kopēšana tiek apstiprināta.
- **Testi:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Uzlabots – Vispirms logs, viss pārējais pēc tam
- **Logs pēc starta vairs nesastingst:** slēptā iestatījumu lapa agrāk tika salikta katrā startā un bloķēja logu, kamēr lasīja bibliotēku. Tagad tas notiek, kad lapu atverat. Testā ar 8 sekunžu bibliotēku garākais sastingums samazinājās no 8 sekundēm līdz pussekundei (Linux).
- **Viens pēc otra:** darbojošās spēles un pārskats nāk pirmie. Steam pierakstīšanās, Steam katalogs un profila pārbaude seko pa vienam. Bibliotēka arī vairs negaida līdz 20 sekundēm neredzamo pārlūku, kas atjauno pierakstīšanos. Varat izvēlēties *Visu uzreiz* un noteikt pauzes sadaļā “Vispārīgi” (jaunais logs) vai “Papildinājumi” (klasiskais logs).
- **Labots – tieši pirms atjauninājuma sāktais pazuda:** ja nospiedāt “Sākt” un programma atjauninājuma dēļ restartējās, kamēr bibliotēka vēl tika lasīta, jaunā versija par to nezināja. Tagad tā izpildi sāk. Pēc atjauninājuma bibliotēka tiek lasīta vienreiz, nevis divreiz.
- **Labots – aizvērtais logs tagad tiešām beidzas:** vienā datorā klasiskā loga programma pēc aizvēršanas neredzami palika un stundām turēja rezervētus 2 GB. Tagad tā beidzas uzreiz pēc saglabāšanas, tāpat kā jaunais logs.
- **Testi:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Uzlabots – Ceturtdaļa atmiņas
- **Daudz mazāk operatīvās atmiņas:** ar visu Steam katalogu (317 000 programmu) logam vajadzēja 1393 MB, tagad 331 MB (mērīts sistēmā Linux).
- **Izvēlaties jūs:** sadaļā “Kešatmiņa un Steam katalogs” ir *Automātiski*, *Viss atmiņā* un *Tikai aktīvā daļa* (tajā pašā testā 210 MB). *Automātiski* visu patur, sākot no 24 GB iebūvētas atmiņas; robežu un to, cik programmu paliek, var iestatīt. Ar *Tikai aktīvā daļa* veikala meklēšana ar filtriem aizņem dažas sekundes.
- **Vieglāki spēļu procesi:** katras spēles mazais process vairs neielādē iestatījumus. Ar 32 spēlēm vienlaikus tas saskaitās.
- **Testi:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Labots
- **Jaunais logs un servera režīms:** ja uz jautājumu, vai beigt darbojošos servera režīmu, atbildēja “Jā”, nekas nenotika, tikai tika apgalvots, ka tas ir beidzies. Tagad tas tiešām beidzas.

## [2.0.1] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Labots – Qt
- **Jaunais logs (Qt) iestrēgst daudz retāk:** fona darbs tagad pakāpjas malā, kamēr logs zīmē.
- **Testi:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Pievienots – Gada pārskats
- **Jūsu datora personāllieta:** poga *Gada pārskats* statistikas lapā atver lietu ar piecām lapām: Laika karte, Maiņas, Pienākumi, Apbalvojumi, Atsauksme. Katru lapu var saglabāt kā attēlu.
- **Tikai pierādītais:** tas skaita pierakstītās izpildes un Steam atbloķēšanas laikus, neko neaplēš un pasaka, no kuras dienas dati ir. Pirmajā startā tas vecākas izpildes nolasa no pašas programmas žurnāla. Ja ir vairāki Steam konti, tas to izlaiž, jo žurnāls nepasaka, kuram izpilde piederēja.
- **Sešas opcijas:** piemēram, spēļu skaits sarakstā, spēļu nosaukumu slēpšana vai lietišķi teikumi bez piemiegtas acs.
- **Testi:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Labots – Kešatmiņu saraksts
- Klikšķis uz *Birku nosaukumi* vai *Darbnīcas nosaukumi un versijas* kešatmiņu sarakstā atkal rāda, kam kešatmiņa vajadzīga, nevis neko.
- **Testi:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Labots – Logs paliek savā monitorā
- **Pēc atjauninājuma, kad logs minimizēts:** mazs logs pēc tam varēja atvērties galvenajā monitorā. Tagad to noliek vietā, pirms to minimizē.
- **Pārvietots vai paslēpts:** maksimizēts logs, ko ar Win + Shift + bultiņu pārvietoja uz citu monitoru, nākamreiz tur arī atveras, un logs, kas paslēpts blakus pulkstenim, patur savu pēdējo vietu.
- **Testi:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Labots – Spēles laiks tiek skaitīts vienreiz
- **Pēc apturēšanas vai pauzes:** izpilde vairs netiek pieskaitīta stundām, ko Steam jau atjauninājis. Agrāk tādas spēles noturēja par pabeigtām un nākamajā startā izlaida, līdz programmu restartēja.
- **Testi:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Mainīts – Kārtīgs jauns logs ar tālummaiņu
- **Katram darbam savs izvēlnes ieraksts:** *Spēles laiks*, *Sasniegumi* un *Bezmaksas pakotnes* tagad ir līdzās, sakārtoti zem *Idlošana*, *Spēles* un *Rezultāti*. Izvēlne rāda to nosaukumus un cik spēļu darbojas.
- **Pārslēgts nozīmē pārslēgts:** klikšķis uz *Sasniegumi* vairs neatstāj stāvam veco spēles laika sarakstu, kamēr programma ir aizņemta. Meklēšanas lauki atkal ir virs savām kolonnām.
- **Tālummaiņa:** palieliniet vai samaziniet sarakstus ar pogām blakus meklēšanai, Ctrl + peles ritenīti vai Ctrl + un Ctrl − (70–250 %). Palielināt var arī visu logu (80–200 %, pēc restartēšanas).
- **Iestatījumi kā sistēmā Windows:** kompakti, vidū un sakārtoti piecās jomās, nevis izstiepti pār visu ekrānu. Atjauninājumiem ir sava lapa.
- **Testi:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Jaunums – Rindu numuri katrā spēļu sarakstā
- **Numuri pašā kreisajā malā:** sarakstos *Spēles laiks* un *Sasniegumi* rindas tagad ir numurētas, kā jau bija pie bezmaksas pakotnēm: vienkārši numuri, kas ritinot rāda, kurā saraksta vietā esat. Pēc katras jaunas secības, cilnes vai meklēšanas tie atkal sākas ar 1.
- **Tikai orientieris:** numuri neko nekārto; secība joprojām nāk no izvēlnes. Klikšķis uz “#” neko nemaina, un nederīgais meklēšanas lauks virs tā pie bezmaksas pakotnēm ir prom.
- **Var izslēgt:** jauna opcija abu logu iestatījumos, glabājas kā `row_numbers` failā `config.json`.
- **Testi:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

- **Testi:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Labots – Jaunais logs ir plūstošs un rāda savus sarakstus
- **Filtri atkal rāda savas spēles:** *Atlikušie*, *Gatavs* un citi sasniegumu filtri pēc klikšķa palika tukši. Tā pati kļūda bija pie *Bezmaksas pakotnes*, krātuves pārvaldnieka un tirgus. Pārslēgšanās tagad aizņem dažas sekundes simtdaļas.
- **Pārbūvēta ritināšana:** viens slīdējums, kas ritenītim seko uzreiz un nekad neieilgst, kad programma ir aizņemta. Slīd arī skārienpaliktņi un brīvi griežami ritenīši. Rindas tiek uzzīmētas vienreiz un tad tikai pārvietotas.
- **Attēli ir klāt pirms jums:** saglabātie visas bibliotēkas attēli pēc starta tiek ielasīti atmiņā. Trūkstošie klusi tiek paņemti no Steam.
- **Spēles laiks un sasniegumi pārslēdzas uzreiz,** un lēna Steam atbilde pēc neizdevušās spēles logu vairs neaizkavē.
- **Pielāgojams:** slīdējuma sajūta, uzzīmētās rindas, lasīšana uz priekšu, ielāde uz priekšu un atmiņa attēliem (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` failā `config.json`).
- **Testi:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Labots – Mazi logi
- **Jaunais logs:** šaurā logā pogu rindas turpinās otrā rindā, filtru panelis salokās, un spēļu nosaukumi paliek lasāmi, nevis sarūk līdz trim burtiem.
- **Klasiskais logs:** statusa rinda apakšā un SteamDB importa pogas bija izstumtas no attēla un atkal ir redzamas. Pogu rindas turpinās otrā rindā, un *Bezmaksas pakotnes* filtri zemā logā salokās vienā rindā (klikšķis uz virsraksta tos atver).
- **Komandrinda un serveris:** mainīti ģimenes un mērķa iestatījumi tagad tiek pamanīti arī, kamēr bibliotēka ielādējas.
- **Testi:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Mainīts – Jaunais logs (Qt)
- **Plūstošs un mūsdienīgs:** programma atveras ar jaunu logu. Saraksti ritinās plūstoši un apstājas pie veselām rindām, un tas izskatās vienādi sistēmās Windows, macOS un Linux. Katra lapa un katra opcija ir pārvākusies.
- **Dizaini un skrejošā gaisma:** gatavi dizaini vai jūsu krāsas un krāsaina gaisma, kas skrien apkārt logam, kartītēm vai tabulai. Visu var pielāgot un izslēgt.
- **Bez grafikas pārklājuma:** logs zīmē bez Direct3D un OpenGL, tāpēc MSI Afterburner un RivaTuner tajā nejaucas.
- **Klasiskais logs pagaidām paliek:** poga apakšā pa kreisi programmu restartē ar to, poga tā iestatījumos ved atpakaļ uz jauno logu (Qt). Spēles darbojas tālāk.
- **Labi zināt:** lejupielāde ir lielāka, jo līdzi nāk Qt. Kur jaunais logs nevar atvērties (piemēram, macOS pirms 14), pats atveras klasiskais.
- **Labots – pēc pauzes:** ja programma bija pauzējusi, jo spēlējāt, tika lietota cita ierīce vai tā noteica grafiks, pauzētās spēles tūlīt pēc restartēšanas atkal beidzās un izkrita no izpildes. Tagad tās turpina.
- **Testi:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Labots – Restartēšana pēc atjauninājuma
- **Logu var lietot uzreiz:** veikala katalogs un cenu saraksts tiek lasīti fonā. Agrāk programma ap desmit sekundes pēc starta varēja rādīt “nereaģē”.
- **Darbojošās spēles vairs netiek rādītas kā apturētas:** kamēr jaunā versija tās nav pārņēmusi, tā raksta, ka tās tiek pārņemtas. *Sākt* tikmēr paliek bloķēts, tāpēc neviena spēle nedarbojas divreiz.
- **Īstais monitors:** maksimizēts logs atveras tajā monitorā, kurā tas bija, nevis galvenajā.
- **Testi:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Pievienots – Komandrinda un servera režīms
- **Rakstīt, nevis klikšķināt:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` un citas komandas vada darbojošos programmu, ar `--json` un izejas kodiem skriptiem.
- **Servera režīms:** `steam-idle serve` darbojas bez neviena loga, ar tiem pašiem iestatījumiem, grafikiem, pauzēm, tālvadību un MI piekļuvi. Tas gaida Steam, pauzē, kad Steam nav, un kārtīgi apstājas.
- **Docker attēls:** `ghcr.io/rheinwolf/steam-idle-automation:server` ar Steam un pārlūka logu, lai pierakstītos. Pierakstāties pats. Pierakstīšanās un idlošana konteinerā ar īstu kontu vēl nav pārbaudīta.
- **Pielāgojams:** jauna iestatījumu grupa *Komandrinda un servera režīms* (`cli_*`, `server_*` failā `config.json`). Sasniegumiem katru reizi vajag `--yes`.
- **Testi:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Labots – Peles ritenītis ritināja divus logus reizē
- **Ritinās tikai logs zem peles:** ja bija atvērta cilne *Iestatījumi*, peles ritenīša griešana otrā logā (saglabājumi, sasniegumi, saraksti, jebkurš dialogs) ritināja arī iestatījumu lapu aiz tā. Iestatījumu lapa klausījās katru ritenīša notikumu visā programmā. Tagad tā ritinās tikai tad, kad pele ir virs pašas lapas; teksta lauks vai saraksts lapā, ko vēl var ritināt, ritenīti patur, un nolaižams saraksts vai skaitļu lauks lapu vairs nekustina, kamēr mainās tā vērtība.
- **Testi:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Labots – Logs sastinga pie “Meklēt atjauninājumus”
- **Vairs nesastingst:** ja Windows neļauj programmai rakstīt savā mapē (parasti instalācija visiem lietotājiem mapē Program Files), *Meklēt atjauninājumus* un automātiskā pārbaude ik pēc 6 stundām sasaldēja visu logu, tiklīdz tika atrasta jauna versija. Idlotās spēles turpināja fonā, līdz programmu aizvēra. Iemesls bija iebūvētā atjauninātāja rakstīšanas pārbaude: Windows atbild “access denied”, bet Python pagaidu failu funkcija to saprot kā “šis nosaukums ir aizņemts” un mēģina nākamo, līdz ap diviem miljardiem reižu. Tagad pārbaude uzraksta vienu parastu izmēģinājuma failu un atbild uzreiz.
- **Svarīgi versijām 1.3.8–1.4.3:** vienreiz instalējiet 1.4.4 ar `…-Windows-Setup.exe` no laidienu lapas; vecās versijas atjaunināšanas logs sastingtu atkal.
- **Testi:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Pievienots – Programma runā 17 valodās
- **15 jaunas valodas:** angļu un vācu valodai pievienojas franču, spāņu, itāļu, portugāļu (Brazīlija), nīderlandiešu, poļu, krievu, ukraiņu, turku, japāņu, ķīniešu (vienkāršotā), ķīniešu (tradicionālā), korejiešu, arābu un hindi – visi programmas ap 1530 teksti, ar tiem pašiem vietturiem (tests pārbauda katru).
- **Seko sistēmas valodai:** *Iestatījumi → Valoda* sākas ar automātisko izvēli pēc sistēmas (ieteicams). Programma tad lieto Windows displeja valodu (macOS/Linux sistēmas lokalizāciju) un atgriežas pie angļu, ja šī valoda nav starp 17. Jebkuru valodu var izvēlēties arī ar roku; `config.json` to glabā kā `language` (tukšs = automātiski). Izmaiņa stājas spēkā pēc restartēšanas, un programma to pasaka.
- **Skaitļi un Steam teksti saskan:** valodas, kas raksta 1,5, dabū decimālkomatu, un Steam lapas un sasniegumu nosaukumi tiek prasīti izvēlētajā valodā (hindi lieto angļu, jo Steam hindi nav).
- Arābu valoda tiek rādīta no kreisās uz labo, jo Tkinter nav izkārtojuma no labās uz kreiso. Flutter programma joprojām runā angliski un vāciski.
- **Testi:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Atsevišķu izmaiņu nav – skatiet [kopīgo izmaiņu žurnālu](CHANGELOG.md).
- **Testi:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Pievienots – Glabāt kešatmiņā visu Steam katalogu, kešatmiņas savā mapē
- **Viss Steam katalogs (pēc izvēles, pēc noklusējuma izslēgts):** iestatījums visa Steam kataloga glabāšanai kešatmiņā ielādē programmu sarakstu un sasniegumu skaitu **katrai Steam programmai** (Web API atslēga + SteamID64) un palaiž Steam profila pārbaudi (“Steam vēl iepazīst šo spēli”) katrai spēlei ar sasniegumiem – vispirms jūsu spēlēm. Jauna spēle tad jau ir zināma, kad tā ierodas. Saglabāts, sakārtots no 0 līdz ∞, failā `steam_catalog.json`.
- **Atjaunināt vai izveidot no jauna:** *Atjaunināt katalogu* vaicā tikai par jaunām un mainītām programmām (arī automātiski reizi dienā); *Veidot katalogu no jauna …* pēc jautājuma izdzēš `steam_catalog.json` un `profile_features_cache.json` un sāk no nulles. Pirmā pilnā profila pārbaude fonā ilgst ap divām dienām (viena veikala lapa ik pēc 2,5 sekundēm), pēc tam pievieno tikai jaunas spēles.
- **Bezmaksas pakotnes** lieto kataloga sasniegumu skaitu un Steam par to vairs nevaicā.
- **Kešatmiņas mape:** katra kešatmiņa tagad dzīvo savā mapē, šķirti no iestatījumiem un progresa – noklusējums `<data folder>\cache`, iestatījumos var izvēlēties jebkuru citu mapi. Esošās kešatmiņas tur pārvācas vienreiz, nekas netiek pārrakstīts vai ielādēts vēlreiz; programmas atjauninājumi tās nekad neaiztiek. Abas programmas lieto vienu mapi (`config.json` atslēga `cache_dir`).
- **Testi:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Pievienots – Īstas Windows ARM64 lejupielādes
- **Windows ARM64:** jaunas lejupielādes ARM klēpjdatoriem (piem., Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Logs darbojas kā īsts ARM64 kods, nevis Windows x64 emulācijā.
- **Steam daļa paliek x64:** Valve Steam bibliotēku (`steam_api64.dll`) izdod tikai x64, un ARM64 programma to ielādēt nevar. Tāpēc katras spēles mazais process paliek x64 un darbojas Windows emulācijā, tāpat kā pats Steam ARM klēpjdatoros. ARM64 lejupielādē tas ir kā `steam_worker_x64.exe`.
- **Atjauninājumi paliek ARM64:** ARM64 versija atjauninās tikai uz ARM64 failiem, x64 versija tos neņem nekad.
- **Testi:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI abas programmas būvē īstā Windows ARM64 datorā

## [1.1.7] – 2026-12-20

### Mainīts – Katrs JSON fails ir lasāms un sakārtots
- **Sakārtots no A līdz Z, no 0 līdz bezgalībai:** katrs datu fails, ko programma raksta (iestatījumi, pabeigto spēļu saraksti, Steam profila pārbaude, veikala kešatmiņas, cenas …), ierakstus tagad uzskaita lasīšanas secībā: nosaukumus pēc alfabēta, AppID pēc vērtības (9 pirms 10 pirms 100). Jauna pārbaudīta spēle tiek ielikta savā vietā, nevis pievienota beigās.
- **Visur lasāms:** visi JSON faili tagad lieto lasāmo izkārtojumu ar vienu ierakstu rindā, neviens vairs nav viena bezgalīga rinda. Žurnāla fails paliek, kāds ir.
- **Secība, kam ir nozīme, paliek:** saraksti, kuros secība ir svarīga (kolekciju kārtulas, meklēšanas secība, laika līnijas), to patur. AppID saraksti (izņēmumu saraksts, papildu AppID, pauzes izņēmumi) tiek saglabāti sakārtoti.
- **Vienādi abās programmās:** Python un Flutter raksta vienu un to pašu failu. Esošie faili tiek sakārtoti nākamajā saglabāšanas reizē.
- **Testi:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` paplašināts

## [1.1.6] – 2026-12-20

### Pievienots – Katram laidienam ir pakotne
- **Pakotnes katram laidienam:** darbplūsma *Record a deployment* tagad pārbauda arī, vai versijai ir pakotne vietnē ghcr.io. Ja tās nav, tā to vienreiz uzbūvē no šīs versijas taga un publicē. Trūka tikai 0.0.3; visiem pārējiem laidieniem tā jau bija.
- **Izvietojumi katram laidienam:** visi 111 laidieni, no 0.0.3 līdz 1.1.4, tagad ir pierakstīti kā GitHub izvietojumi ar saiti uz savu laidiena lapu.
- **Testi:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Mainīts – Windows .exe faili programmai Microsoft Defender vairs neizskatās pēc ļaunatūras
- **Savs palaidējs:** Microsoft Defender mašīnmācīšanās v1.1.4 Portable versiju nosauca par “Trojan” – maldīga trauksme. Iemesls ir gatavais PyInstaller palaidējs (mazais izpakotājs .exe sākumā), kas baits baitā ir kopīgs tūkstošiem ļaunatūras paraugu. Katrs laidiens tagad savu palaidēju kompilē no pirmkoda, un pārbaude aptur laidienu, ja iezogas gatavais.
- **Faila dati:** katrs Windows .exe tagad nosauc savu izdevēju (Rheinwolf), produktu, versiju un autortiesības (labais klikšķis → *Rekvizīti* → *Detalizēta informācija*).
- **BUJ:** ko darīt, ja Defender vai cits vīrusu skeneris ziņo par programmu.
- **Testi:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Pievienots – Pilns ceļvedis, katrs laidiens kļūst par izvietojumu
- **Ceļvedis atkal pilns:** README ceļvedis (angļu un visos 16 tulkojumos) atkal uzskaita katru izdoto versiju, no 0.0.2 līdz 1.1.4. Jauns tests gādā, lai neviena versija nevarētu iznākt bez savas ceļveža rindas.
- **Izvietojumi:** katrs pabeigts laidiens tagad tiek pierakstīts kā GitHub izvietojums (vide *release*) ar saiti uz savu laidiena lapu – tikai tad, kad augšupielādēti visi faili. Vecākas versijas var pierakstīt ar jauno darbplūsmu *Record a deployment*.
- **Testi:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Pievienots – Steam profila pārbaude: izskaidrota iestatījumos + sākt no jauna
- **Iestatījumi rāda pārbaudi:** zem *Kā Steam profilā* rinda tiešraidē pasaka, cik tālu tā ir (piem., *pārbaudītas 1514 no 2600 spēlēm – darbojas, vēl ne vairāk kā ap 45 min*; kad pabeigts: cik ieskaita, cik Steam izlaiž, cik nav veikala lapas), un vienkārši paskaidro, kāpēc skaitlis sākas kā aplēse un spēli pēc spēles kļūst precīzs.
- **Sākt pārbaudi no jauna …** (vispirms pajautā) pilnībā izdzēš `profile_features_cache.json` kopā ar rezerves kopiju un katru spēli pārbauda vēlreiz – ja skaitlis izskatās nepareizs vai pārbaude apstājās ar kļūdām. Vēl darbojoša pārbaude apstājas un veco failu atpakaļ uzrakstīt nevar.
- **Labots – pārāk liels Steam profila skaitlis:** saīsinātie ceļi “vairāk nekā 100 sasniegumu” un “Steam kolekcijas kārtis” skaitījās kā “profils ieskaita” – vecākām spēlēm tas ir nepareizi (“18+”: 5000 sasniegumu, “Deuterium Wars”: kārtis, abas Steam izlaiž). Tagad tiek lasīta katras spēles veikala lapa; vecās kešatmiņas savas “ieskaita” atbildes vienreiz aizmirst un pārbauda vēlreiz.
- **Testi:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Pievienots – Turpināt darboties blakus pulkstenim + loga atmiņa
- **Ko dara X:** *Iestatījumi → Papildinājumi → Loga poga X*: katru reizi pajautāt, turpināt darboties blakus pulkstenim vai iziet. Jautājumā ir rūtiņa, lai izvēli atcerētos.
- **Ikona blakus pulkstenim (paziņojumu apgabals):** kreisais klikšķis = mazs pārskats programmas krāsās (spēles laiks, sasniegumi, bezmaksas pakotnes ar statusu, progresa joslu, skaitļiem un atlikušo laiku), dubultklikšķis = atvērt logu, labais klikšķis = izvēlne ar statusu, *Atvērt logu*, sākt/apturēt spēles laiku un sasniegumus un *Iziet*. Uzrakstā redzams kopsavilkums vienā rindā. Pēc izvēles: tur paslēpj arī minimizēšanas poga. Runā tieši ar Windows, bez papildu pakotnēm.
- **Loga atmiņa:** monitors, vieta, lielums un maksimizēts/pilnekrāns (**F11**) nākamajā startā atgriežas. Ja tā monitora vairs nav, logs atveras galvenajā monitorā, nevis ārpus ekrāna.
- **Automātiskā palaišana *minimizētā veidā*** nonāk blakus pulkstenim, ja ikona tiek lietota.
- **Testi:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Labots – *Savienot Claude Desktop* ar jaunākām Claude Desktop versijām
- **Atkal īstais fails:** jaunākas Claude Desktop versijas savus datus pārvāca uz `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Poga vēl rakstīja vecajā mapē, kur palikusi tikai piezīme par pārvākšanos, tāpēc Claude programmu nekad neieraudzīja. Tagad tā atrod jauno mapi (tieši vai pēc piezīmes) un raksta tur; kad Claude ir pārvācies, vecās mapes tiek liktas mierā.
- **“Savienots” saka taisnību:** vecs ieraksts mapē, ko Claude vairs nelasa, par savienojumu vairs neskaitās.
- 🔒 Joprojām tikai faili ar nosaukumu `claude_desktop_config.json`, mapē `Claude` vai mapē `claude_<id>` tieši iekš `Claude-Data`. No piezīmes tiek ņemts tikai mapes nosaukums, nekad ceļš.
- **Testi:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Pievienots – MI palīgi (MCP)
- **MI asistenti (MCP):** programma runā **MCP** (Model Context Protocol) – atvērtajā standartā, ko saprot Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio un daudzi citi. Viena saskarne visiem MI – nevienam nevajag savu.
- *Iestatījumi → MI asistenti (MCP) → Atļaut MI asistentus.* Noklikšķiniet uz **Savienot Claude Desktop** – vai uz **Citas MI lietotnes…**, izvēlieties savu lietotni un nokopējiet parādīto tekstu.
- **Vienmēr (tikai lasīt):** visu trīs režīmu statuss ar atlikušo laiku · meklēšana lielajos sarakstos (tūkstošiem spēļu) pēc nosaukuma, stāvokļa, progresa, stundām vai atlikušajiem sasniegumiem · saraksta statistika · vienas spēles atrašana visur · žurnāls (noslēpumi izfiltrēti) · notikumi (izpilde pabeigta, mērķis sasniegts, pakotnes pievienotas) · šī rokasgrāmata 17 valodās.
- **Tikai ar *Atļaut vadību*:** sākt/apturēt spēles laiku, sasniegumus un bezmaksas pakotnes · pārlādēt bibliotēku · spēļu skaits reizē · sākt/apturēt vienu spēli. Sasniegumiem papildus vajag jūsu *jā* sarakstē: MI vispirms ir jāpajautā.
- 🔒 Klausās **tikai 127.0.0.1** – nekas jūsu tīklā vai internetā to nevar sasniegt. Vajag **savu atslēgu** (ne tālruņa kodu). 10 nepareizas atslēgas to bloķē uz minūti. Nekad neizsniedz Steam Web API atslēgu, pierakstīšanās sīkfailus, tālruņa kodu vai tā noslēpumu. Žurnāla rindas tiek filtrētas.
- **Testi:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Pievienots – Sasniegumu skaits kā Steam profilā
- **Divi skaitļi, katru var ieslēgt vai izslēgt:** *Visa bibliotēka* saskaita visus visu jūsu spēļu sasniegumus (kā līdz šim). *Kā Steam profilā* izlaiž spēles, kuru veikala lapā rakstīts “Steam vēl iepazīst šo spēli” – Steam tās neieskaita profila sasniegumu un pabeigto spēļu skaitļos, tāpēc profils rādīja mazāk. Abi slēdži ir iestatījumos blakus *dabiskajai atbloķēšanai*; *Kāpēc divi skaitļi?* to sīki izskaidro.
- **Kā programma to uzzina:** vairāk nekā 100 sasniegumu vai Steam kolekcijas kārtis skaitās vienmēr; citādi veikala lapa tiek vienreiz nolasīta (viena lapa ik pēc 2 sekundēm, lai Steam nekad nebloķētu) un iegaumēta failā `profile_features_cache.json` (kopīgs abām programmām).
- **Testi:** 9 jauni testi (`test_profile_features.py`), 579 kopā.

## [1.0.8] – 2026-12-20

### Pievienots – Apvienotais mērķis: maksas spēles pēc cenas, viss pārējais pēc spēles laika
- **Jauns mērķa režīms *Apvienots*:** spēles ar cenu idlo līdz savam cenas par stundu mērķim (piemēram, 0,00 €/h), bet bezmaksas spēles, bezmaksas licences, programmas, rīki un spēles bez cenas idlo līdz fiksētajam mērķa spēles laikam – abi vienā izpildē.
- **Drošs sākums:** kamēr cenas vēl ielādējas, nekas nesākas; ja mērķa spēles laiks ir 0, tiek idlotas tikai spēles ar cenu.
- **Mērķa maiņa izpildes laikā:** pārslēgšanās starp fiksētu spēles laiku, bezgalīgu, cenu par stundu un apvienoto (vai stundu vai €/h mērķa maiņa), kamēr spēles laiks darbojas, tagad vispirms pajautā. Pēc “Jā” rinda tiek izveidota no jauna, un darbojošās spēles, kuru atlikušais laiks mainās, uzreiz restartējas ar jauno atlikušo laiku – jau nostrādātais laiks skaitās.
- **Testi:** 6 jauni testi (`test_price_target.py`, `test_live_retarget.py`), 570 kopā.

## [1.0.7] – 2026-12-20

### Pievienots – Kopējais atlikušais laiks visiem trim režīmiem
- **Viens beigu laiks visam:** jauna josla *Kopējais atlikušais laiks (visi režīmi)* pārskata augšā pasaka, cik ilgi vēl, līdz bezmaksas pakotnes ir visu aktivizējušas, visi sasniegumi ir atbloķēti un katra spēle ir sasniegusi savas mērķa stundas. Režīmi darbojas līdztekus, tāpēc tā nav trīs atlikušo laiku summa, bet brīdis, kad ir gatavs lēnākais režīms – *šaurā vieta*, nosaukta tieši blakus datumam.
- **Apzināti līdztekus:** aktivizētās spēles ierodas izmērītajā bezmaksas pakotņu ātrumā, spēle ar sasniegumiem vispirms tiek atbloķēta un pēc tam idlota, sasniegumi un spēles laiks patur savus ierobežojumus un dala Steam 32 vietas. Jūsu dienas ritms darbības laiku pārvērš īstā datumā. Kad nekas nedarbojas, tā priekšskatījumā rāda jūsu atzīmētos bezmaksas pakotņu soļus. Novietojiet virs tās peli, lai redzētu aprēķinu soli pa solim.
- **Testi:** 13 jauni testi (`test_total_eta.py`, gadījumi, kopīgi ar Flutter programmu), 564 kopā.

## [1.0.6] – 2026-12-20

### Mainīts – iestatījumu lapa izmanto lielu ekrānu platumu
- **Līdz trim kolonnām:** platā logā (no apmēram 2100 px, piem., 32" ekrāns pilnekrānā) cilne *Iestatījumi* savas grupas rāda trīs kolonnās, no apmēram 1300 px divās, zem tā vienā kā līdz šim. Kura grupa ir kurā kolonnā, ir nemainīgi, tāpēc nekas nelēkā.
- **Rindas turpinās, nevis tiek nogrieztas:** pogu un lauku rindas, kas šaurākā kolonnā vairs neietilpst, turpinās nākamajā rindā, un garie norāžu teksti pielāgojas kolonnas platumam.
- **Testi:** 3 jauni testi (`test_settings_layout.py`), 551 kopā.

## [1.0.5] – 2026-12-19

### Labots – “sesija beigusies”, kaut gan bijāt pierakstījies
- **Vairs nav nepatiesa “sesija beigusies”:** pēc apmēram 30 aktivizēšanām dažās minūtēs Steam nākamās atbildēja, sūtot uz savu pierakstīšanās lapu – kaut gan pati pierakstīšanās bija kārtībā (pārbaude katru reizi teica *pierakstījies*). Programma to noturēja par beigušos sesiju, atjaunoja to atkal un atkal un beigās prasīja jaunus sīkfailus. Tagad tā pārbauda pierakstīšanos: pierakstījies, bet nosūtīts uz pierakstīšanās lapu = Steam aktivizēšanas ierobežojums, tāpēc sākas parastā atpūta un sesija tiek likta mierā.

### Mainīts – Bezmaksas pakotnes tikai aktivizē pakotnes
- **Vairs nav automātiskās norises:** *Sākt* pie bezmaksas pakotnēm tagad tikai aktivizē pakotnes – ar atpūtu un, ja ieslēgts, bezgalīgo ciklu, kas pēc atpūtas paņem nākamās pakotnes. Slēdžu *Pārlādēt bibliotēku*, *Atbloķēt sasniegumus* un *Idlot spēles laiku* vairs nav: sasniegumus un spēles laiku sāk to pašu cilnēs, un bezmaksas pakotnes tos vairs nepārņem. Vecie iestatījumi tiek izslēgti automātiski.
- **Testi:** 7 jauni testi (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 kopā.

## [1.0.4] – 2026-12-19

### Labots – Katrs laidiens satur tieši savu versiju
- **Laidiens būvē īsto commit:** katrs laidiena būvēšanas darbs tagad paņem tieši to commit, kas to palaida. Agrāk darbs ņēma to, uz ko `main` rādīja tā sākumā, tāpēc izmaiņu pieprasījums, kas tika sapludināts būvēšanas laikā, varēja nonākt zem iepriekšējā versijas numura, vai versija tika izlaista (v1.0.0 tā palika bez lejupielādēm).
- **Testi:** 3 jauni testi (`test_release_workflow.py`), 541 kopā.

## [1.0.3] – 2026-12-19

### Labots – pakotnes tiek pievienotas tādā secībā, kādā tās rāda saraksts
- **Redzamā augša tiek ņemta pirmā:** ar *Veikala skenēšana: jaunākie* un sarakstu, kas sakārtots pēc sasniegumiem, tika ņemti jaunākie nosaukumi (bieži bez zināma sasniegumu skaita, tātad tālu lejā sarakstā), bet saraksta augša nekustējās. Tagad pakotnes tiek ņemtas tieši tādā secībā, kādā tās rāda saraksts: nosaukums augšā tiek pārbaudīts, pievienots un pazūd no saraksta *Atvērtās*, tad uz augšu pavirzās nākamais.
- **Testi:** 3 jauni testi (`test_claim_follows_view.py`), 538 kopā.

## [1.0.2] – 2026-12-19

### Labots – Saglabāšana, kas iztur avārijas, abas programmas vienlaikus
- **Vairs nav pazudušu vai pa pusei uzrakstītu failu:** katrs datu fails (iestatījumi, pabeigtās spēles, bezmaksas pakotņu vēsture, kešatmiņas, tālvadības sertifikāts …) tiek ierakstīts pagaidu failā ar unikālu nosaukumu, pārbaudīts un tikai tad nomainīts. Pēc avārijas, strāvas pārtraukuma vai pilna diska paliek iepriekšējā versija.
- **Automātisks labojums:** pēdējā labā versija paliek kā `<file>.bak`. Bojāts fails startā tiek atjaunots no tās, bojātais tiek paturēts kā `<file>.corrupt`, un programma jums to pasaka.
- **Python un Flutter vienlaikus:** saglabājot tiek ierakstīti tikai jūsu mainītie iestatījumi un paturēts tas, ko pa to laiku mainījusi otra programma (viens un tas pats iestatījums: uzvar vēlākā saglabāšana); pabeigto spēļu saraksti tiek apvienoti.
- **Neizdevusies saglabāšana tiek parādīta:** pilns disks vai trūkstoša rakstīšanas atļauja tagad dod skaidru ziņojumu, nevis neizdodas klusi.
- **Žurnālā paslēpts vairāk noslēpumu:** arī tālvadības pilnvara un savienošanas kods un IsThereAnyDeal atslēga tiek aizsegti.
- **Laidiens tikai ar zaļiem testiem:** laidiens tiek būvēts tikai tad, kad visi Python un Flutter testi ir izturēti.
- **Dokumentācija:** README ievads, baneris un virsraksti izlaboti visās 17 valodās; viki lapa *Dati un privātums* izskaidro drošo saglabāšanu.
- **Testi:** 35 jauni testi (droša saglabāšana, iestatījumu saderība ar Flutter programmu ar kopīgiem testa datiem, saskarnes teksti, instalētāja AppId), 535 kopā.

## [1.0.1] – 2026-12-19

### Mainīts – Design Alpha: nokopēto failu saraksts, nevis griežamā ikona
- **Design Alpha instalētājs – failu saraksts tiešraidē:** instalēšanas lapā Design Alpha instalētājs tagad rāda katru tikko nokopēto failu sarakstā, kas ritinās līdzi, ar skaitītāju (*nokopēti 123 faili*). Riņķojošās komētas vairs nav. Parastais instalētājs nav mainīts.
- **Testi:** instalētāja testi atjaunināti, 500 kopā.

## [1.0.0] – 2026-12-19

### Labots – Agrīnā piekļuve netika atpazīta, nepareiza atpūta
- **Agrīnā piekļuve tagad tiek atpazīta:** 0.9.8 pie Idle Medieval Tavern vēl rakstīja “nav bezmaksas SubID”. Iemesls: katra Steam veikala lapa satur stila kārtulu, kas piemin pirkšanas lodziņu, pat ja lapā tāda nav, un pārbaude to noturēja par īstu. Tagad skaitās tikai īsts pirkšanas lodziņš, tāpēc saraksts saka *agrīnā piekļuve bez pirkšanas iespējas – jauniem spēlētājiem vairs netiek pārdota*. Ja `/api/appdetails` par programmu neko nezina (izņemtas spēles), tiek lasīta arī pati veikala lapa, nevis rakstīts “jūsu kontam nav veikala lapas”.
- **Slēgtie izmēģinājumi:** Gridiron, NightSpawn un līdzīgas lapas piedāvā tikai *Request access* – saraksts tagad saka *slēgts izmēģinājums – tikai ar “Request access” veikala lapā*.
- **Par ierobežojumu lemj Steam, nevis mūsu skaitītājs:** mūsu skaitītājs (ap 30 uz 90 minūtēm) Steam ierobežojumu tikai min; ar roku pievienotais un otra programma var to aizsteigt priekšā (tas rādīja 32/30, kaut gan pievienot ar roku vēl varēja). Kad tas saka “pilns”, nākamā pakotne tomēr tiek mēģināta: ja Steam to pieņem, no tā brīža lemj Steam, līdz tas pats ziņo par ierobežojumu; tikai tad sākas atpūta.
- **Testi:** 8 jauni testi (`test_store_page_reason_real.py`), 500 kopā.

## [0.9.9] – 2026-12-19

### Mainīts – Gudrāks instalētājs, jauns izskats pēc izvēles
- **Vispirms tiek aizvērta darbojošās programma:** pirms instalēšanas Windows instalētājs pārbauda, vai programma darbojas no savas instalācijas mapes, un pajautā, vai to aizvērt. Vispirms tas to aizver saudzīgi (kā ar klikšķi uz X, lai idlošana beigtos kārtīgi), un stingri, ja pēc 6 sekundēm tā vēl darbojas. Pārnēsājamās kopijas citur darbojas tālāk.
- **Darbvirsmas īsceļš atjauninot:** atjauninājums tagad rāda ķeksīti *Paturēt darbvirsmas īsceļu*, kas ir atzīmēts, ja īsceļš ir uz jūsu darbvirsmas. Noņemiet to, un īsceļš tiks izdzēsts. Kopīgais instalētājs to pašu dara abām programmām.
- **Design Alpha:** papildu instalētājs `…-Setup-Design-Alpha.exe` jaunā, tumšā izskatā (fona attēls, sveiciena lapa, pakāpeniska parādīšanās, animācija instalēšanas laikā). Tas instalē tieši to pašu programmu.
- **Testi:** 5 jauni instalētāja testi (`test_combo_installer.py`), 492 kopā; Windows mēģinājuma izpilde tagad pārbauda arī aizvēršanu un īsceļu.

## [0.9.8] – 2026-12-19

### Mainīts – Skaidrs iemesls katram nosaukumam bez bezmaksas licences
- **Skaidri iemesli, nevis “nav bezmaksas SubID”:** ja veikala lapa nepiedāvā neko, ko pievienot, saraksts tagad pasaka, kāpēc: *maksā naudu (17,49€, -75%)* spēlēm, kurām ir tikai atlaide vai bezmaksas nedēļas nogale, *agrīnā piekļuve bez pirkšanas iespējas – jauniem spēlētājiem vairs netiek pārdota*, *izņemts no pārdošanas*, *vēl nav iznācis (drīzumā)*, *free-to-play tikai caur Steam klientu* vai *veikala lapā nav pirkšanas iespējas – izņemts vai jūsu reģionā netiek pārdots*. Maksas nosaukumi nonāk grupā *maksā naudu* un pēc nedēļas tiek pārbaudīti vēlreiz. Agrāk izlaistie ieraksti patur veco tekstu, līdz lietojat *Mēģināt izlaistās vēlreiz*.
- **Testi:** 10 jauni testi (`test_no_free_sub_reason.py`), 487 kopā.

## [0.9.7] – 2026-12-19

### Labots – Skaitītāji meklēšanas laikā, logi pareizajā monitorā
- **Skaitītāji, kamēr meklēšana darbojas:** *Ielādētas / kopā* rāda Steam kopskaitu ar *~*, līdz ielādētas visas lapas (Steam to tikai aplēš), un *atvērtās* skaita tikai jau ielādētos nosaukumus – to pašu skaitli, ko cilne *Atvērtās*, piem., *10 530 atvērtās · ~13 104 vēl nav ielādētas*. Agrāk vēl neielādētie nosaukumi skaitījās kā atvērtie (23 634, nevis 10 530). Progresa rinda skan *Ielādētas: 11 600 / ~24 704*.
- **Logi atveras pareizajā monitorā:** papildu logi (pārlādes dialogs, vēsture, licenču tīrīšana …) un ziņojumi atveras vidū virs programmas loga, tajā pašā monitorā. Agrāk Windows tos lika galvenā monitora augšējā kreisajā stūrī – ja programma bija pilnekrānā otrā monitorā, tas izskatījās pēc avārijas.
- **Testi:** 8 jauni testi (`test_dialog_place_and_counts.py`), 477 kopā.

## [0.9.6] – 2026-12-19

### Mainīts – Mēģināt aizsargātos sasniegumus vēlreiz
- **Atkārtošanas poga pārvietota:** *Mēģināt aizsargātos vēlreiz* vairs nav starp sasniegumu cilnēm kā vēl viena cilne. Tā parādās tikai cilnē *Pārbaudītās – aizsargātas*, atstatus un bez skaitļa: *🔁 Mēģināt vēlreiz ▾* atver izvēlni ar *Visi aizsargātie nosaukumi (n)*. Atsevišķu nosaukumu atpakaļ uz *Atlikušie* nosūta ar labo klikšķi › *🔁 Mēģināt šo aizsargāto nosaukumu vēlreiz*.
- **Testi:** 4 jauni testi (`test_retry_protected_menu.py`), 469 kopā.

## [0.9.5] – 2026-12-19

### Mainīts – Bezmaksas pakotņu kešatmiņa ir lasāma
- **Lasāmi kešatmiņas faili:** `free_cache.json` (bezmaksas pakotņu meklēšana) un `appdetails_cache.json` (cenas, pamatspēles) tagad tiek saglabāti kā kārtīgs saraksts: ar atkāpēm, viens ieraksts rindā, nevis viena bezgalīga rinda. Tos var atvērt jebkurā teksta redaktorā un ritināt. Esošie faili kļūst lasāmi nākamajā saglabāšanas reizē (jebkura meklēšana vai *🔄 Pārlādēt*). Programma lasa abus izkārtojumus.
- **Testi:** 3 jauni testi (`test_readable_json.py`), 465 kopā.

## [0.9.4] – 2026-12-19

### Pievienots – Mēģināt aizsargātos sasniegumus vēlreiz, īsta bezmaksas pakotņu pārlāde, rindas izcēlums
- **Mēģināt aizsargātos vēlreiz:** sasniegumu cilnēm ir jauna poga *🔁 Mēģināt aizsargātos vēlreiz (n)*, kā *Mēģināt izlaistās vēlreiz* pie bezmaksas pakotnēm. Tā katru nosaukumu no *Pārbaudītās – aizsargātas* nosūta atpakaļ uz *Atlikušie*, un nākamā sasniegumu izpilde to vēlreiz pārbauda pēc pašreizējā Steam saraksta. Sasniegumus, ko Steam atzīmē kā aizsargātus (tikai serverim), joprojām nevar atbloķēt neviens rīks – mēģināt vēlreiz palīdz, ja spēle ir atjaunināta vai iepriekš kaut kas neizdevās.
- **🔄 Pārlādēt tiešām sāk no nulles:** īss dialogs pajautā, ko izdzēst: meklēšanas kešatmiņu (saraksts, kopskaits, sasniegumu skaiti), programmu datu kešatmiņu (cenas, pamatspēles), automātiski izlaistās (maksā naudu, trūkst pamatspēles, nav bezmaksas pakotnes …) un, ja vēlaties, arī ar roku izlaistās. Izvēle tiek iegaumēta. Jau pievienotie nosaukumi vienmēr paliek. Skaitītāji sāk ar 0 un atkal aug, kamēr tiek pārmeklēts viss veikals. *⚡ Ielādēt VISAS* turpretī visu patur un tikai turpina tur, kur pēdējā meklēšana apstājās.
- **Rindas izcēlums pazūd:** klikšķis jebkur ārpus saraksta (virs tā, uz pogas, citā sarakstā) vai saraksta tukšā vietā tagad noņem izcelto rindu. Izvēloties ierakstu no labā klikšķa izvēlnes, tas paliek.
- **Atjaunināšanas kļūdas atkal tiek rādītas:** ja atjauninājuma lejupielāde neizdevās, logs tagad rāda Steam Idle Automation kļūdas ziņojumu, nevis klusi nobrūk.
- **Testi:** 12 jauni testi (`test_retry_protected_reload.py`), 462 kopā.

## [0.9.3] – 2026-12-19

### Labots – Bezmaksas pakotnes: bezmaksas pamatspēles, maksas spēles, atkārtošanas poga
- **Vispirms bezmaksas pamatspēle:** ja DLC vajag pamatspēli, kas pati ir bez maksas (free-to-play vai -100 % akcija), programma vispirms pievieno pamatspēli un tad DLC, nevis izlaiž DLC uz visiem laikiem. Dažas free-to-play spēles (piem., *Simutrans*) var pievienot tikai Steam klientā – tad DLC to pasaka, un labais klikšķis › *Pievienot pamatspēli programmā Steam (klientā)* atver Steam instalēšanas logu (vienkārši aizveriet to, spēle paliek jūsu bibliotēkā).
- **Izlaistās atgriežas pašas:** DLC, kas gaida pamatspēli, atgriežas sarakstā *Atvērtās*, tiklīdz pamatspēle jums pieder.
- **Maksas spēles vairs netiek mēģinātas:** Steam “bezmaksas” meklēšana uzskaita arī spēles ar bezmaksas nedēļas nogali vai izmēģinājumu (piem., *Battlefield 6* par 17,49 €). Tagad tās tiek izlaistas kā *Maksā naudu*, pirms programma vispār meklē licenci.
- **Atkārtošanas poga salabota:** *Mēģināt izlaistās vēlreiz ▾* atver izvēlni: visas izlaistās pakotnes (izņemot jau piederošās un ar roku izlaistās) vai vienu izlaišanas veidu, katru ar savu skaitu. Agrāk tā atgrieza tikai “noraidītās” pakotnes, tāpēc šķita, ka tā neko nedara. “Maksā naudu” izlaistās tiek pārbaudītas vēlreiz pēc nedēļas.
- **Testi:** 13 jauni testi (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Labots – DLC un modifikācijas bez savas pamatspēles
- **Pamatspēle tiek pareizi atpazīta:** tagad tiek pārbaudītas arī kopienas modifikācijas (piem., *Turok 2: Rok Match*) – Steam veikala dati tām nenosauc pamatspēli, tāpēc programma to nolasa veikala lapā. Ja Steam programmu datu pakalpojums ir aizņemts (ap 200 pieprasījumu 5 minūtēs), tiek pajautāts veikala lapai, tāpēc DLC vairs neizsprūk cauri.
- **Tukšs HTTP 500 vairs nav “iespējama atpūta”:** DLC bez pamatspēles Steam noraida ar tukšu HTTP 500. Programma tagad uzreiz pārbauda veikalā; ja pamatspēles trūkst, pakotne tiek izlaista pavisam (*vajag pamatspēli … – Steam aktivizēšanu noraidīja*) un atpūtas minējumā neskaitās. Ja Steam atsūta savu teikumu, tas tiek rādīts vārdu pa vārdam.
- **Izlaists paliek izlaists:** pakotnes, kas saglabātas kā izlaistas, pēc *Mēģināt visas noraidītās vēlreiz* vairs neparādās cilnes *Atvērtās* augšā ar vecu uzrakstu *Kļūda*. Aktivizējot vienu pakotni ar roku, tiek veiktas tās pašas pārbaudes.
- **Testi:** 13 jauni testi (`test_dlc_base_game.py`), 437 kopā.

## [0.9.1] – 2026-12-19

### Pievienots – Sākt kopā ar datoru un pēc restartēšanas turpināt
- **Automātiskā palaišana:** *Iestatījumi › Sākt kopā ar datoru* pievieno šim izdevumam pierakstīšanās ierakstu (Windows reģistra *Run*, Linux automātiskās palaišanas mape, macOS LaunchAgent; bez administratora tiesībām). Opcijas: *pēc tam turpināt idlot* (ieslēgta) gaida, līdz Steam darbojas, plus nogaidīšanas laiku (60 s, maināms), un atkal palaiž spēles laiku un/vai sasniegumus, ja tie darbojās pirms restartēšanas; *minimizēts* (ieslēgta). Poga “Apturēt” piezīmi izdzēš (`resume.json`, kopīga abiem izdevumiem); loga aizvēršana to nedara, tāpēc strāvas pārtraukums vai Windows atjauninājuma restarts garu idlošanas izpildi vairs nebeidz.
- **Testi:** 13 jauni testi (`test_autostart.py`), 424 kopā.

## [0.9.0] – 2026-12-19

### Dokumentācija – Pilna viki
- **12 viki lapas 17 valodās:** instalēšana, pirmie soļi, spēles laiks, sasniegumi, bezmaksas pakotnes, papildu rīki, tālvadība no tālruņa, iestatījumu uzziņa (katrs iestatījums ar noklusējumu), dati un privātums, BUJ un problēmu novēršana, izstrādātāja ceļvedis.
- **Vienmēr aktuāla:** katra funkcijas vai iestatījuma izmaiņa atjaunina viki tajā pašā izmaiņu pieprasījumā; jauns tests (`tests/test_wiki.py`) pārbauda, vai katra lapa ir visās valodās un vai viki saites darbojas.
- **Pašā programmā nekas nemainās.**

## [0.8.9] – 2026-12-19

### Labots – Bezmaksas pakotnes turpina pēc interneta pārtraukuma
- **Vairs nav nepatiesu kļūdu:** kad internets pazūd, pakotnes vairs netiek atzīmētas kā neizdevušās (“veikala lapas tīkla kļūda”). Programma pamana, ka Steam vispār nav sasniedzams, rāda “📡 Nav interneta 0:12:34” un gaida.
- **Turpina pati:** tā pārbauda ik pēc 10–60 sekundēm un turpina ar to pašu pakotni, tiklīdz savienojums ir atpakaļ; žurnāls pasaka, kad tas pazuda un kad atgriezās. Pārtraukums vairs neskaitās kā Steam noraidījums, tāpēc tas nevar ne izlikties par atpūtu, ne automātiski izlaist labas pakotnes.
- **Veikala skenēšana:** pārtraukums vairs neiztērē skenēšanas mēģinājumus – skenēšana pauzē un turpina tur, kur apstājās.
- **Testi:** 10 jauni testi (`test_offline_resume.py`), 406 kopā.

## [0.8.8] – 2026-12-19

### Dokumentācija – Viki pagaidām paņemta atpakaļ
- **Ieradās par agru:** viki no v0.8.7 pagaidām atkal ir prom, lai vispirms var iznākt v0.8.9. Tā atgriežas pilna ar v0.9.0.
- **Pašā programmā nekas nemainās.**

## [0.8.7] – 2026-12-19

### Dokumentācija – Pilna viki
- **12 viki lapas 17 valodās:** instalēšana, pirmie soļi, spēles laiks, sasniegumi, bezmaksas pakotnes, papildu rīki, tālvadība no tālruņa, iestatījumu uzziņa (katrs iestatījums ar noklusējumu), dati un privātums, BUJ un problēmu novēršana, izstrādātāja ceļvedis.
- **Vienmēr aktuāla:** katra funkcijas vai iestatījuma izmaiņa atjaunina viki tajā pašā izmaiņu pieprasījumā; jauns tests (`tests/test_wiki.py`) pārbauda, vai katra lapa ir visās valodās un vai viki saites darbojas.
- **Pašā programmā nekas nemainās.**

## [0.8.6] – 2026-12-19

### Dokumentācija – Kopienas standarti un viki
- **Kopienas faili:** jauns rīcības kodekss, ceļvedis līdzdarbībai, drošības politika (kā privāti ziņot par ievainojamību), paziņojums par piekļūstamību un atbalsta lapa – viss 17 valodās.
- **GitHub veidnes:** veidlapas kļūdu ziņojumiem un funkciju ierosinājumiem, saite privātiem drošības ziņojumiem un izmaiņu pieprasījuma kontrolsaraksts.
- **Viki:** sākumlapa, instalēšana un BUJ 17 valodās; lapas dzīvo mapē `docs/wiki/` un ar katru push automātiski tiek iekopētas GitHub viki.
- **Pašā programmā nekas nemainās.**

## [0.8.5] – 2026-12-19

### Pievienots – Statistikas panelis
- **Jauna statistikas lapa:** nosaukumi, spēlētās un nekad nesāktās, kopējais spēles laiks, vidējais un mediāna uz spēlētu spēli, spēles laika sadalījuma diagramma un jūsu visvairāk spēlētās spēles. Sasniegumi: atbloķētie no kopskaita, perfektās spēles, sāktās spēles un vidējā pabeigtība.
- **Konta vērtība kā SteamDB:** jūsu bibliotēkas vērtība par parasto cenu, pašreizējo cenu un visu laiku zemāko cenu (IsThereAnyDeal atslēga), nekad nespēlēto spēļu vērtība, jūsu kopējā cena par stundu, cik spēļu jau noapaļojas līdz 0,00 €/h, un divi saraksti: dārgākās stundas un spēles, kas gandrīz ir pie 0,00 €/h. *Ielādēt cenas* veikala cenas paņem bez API atslēgas; savas cenas vienmēr uzvar.
- **Testi:** 6 jauni testi (`test_stats_dashboard.py`), 396 kopā.

## [0.8.4] – 2026-12-19

### Drošība – Drošāki atjauninājumi un tālvadība
- **Pārbaudīti atjauninājumi:** iebūvētais atjauninātājs lejupielādē tikai no GitHub caur HTTPS, pārbauda SHA-256 kontrolsummu, ko GitHub publicē katram laidiena failam, un noraida failu, kas nesakrīt – pirms instalētājs sākas ar administratora tiesībām. Lejupielādes tagad nonāk jaunā privātā pagaidu mapē, un faila nosaukums vairs nevar rādīt ārpus tās.
- **Tālvadība no tālruņa:** kļūdu atbildes vairs nesatur iekšējo kļūdas tekstu (tas varēja atklāt datora mapju nosaukumus), un nepareizo kodu mēģinājumu saraksts ir ierobežots, tāpēc daudzas minošas adreses nevar piepildīt atmiņu.
- **Koda skenēšana pārbaudīta:** visi 118 GitHub koda skenēšanas (CodeQL) atradumi tika izskatīti. Tās ir maldīgas trauksmes: “nekontrolētie” ceļi nāk no jūsu pašu iestatījumiem, vides mainīgajiem, testiem un būvēšanas skriptiem, un programmas vienmēr tiek palaistas bez čaulas. Viens, ko bija vērts nostiprināt, ir salabots: Linux AppImage atrašanās vietai uzticas tikai tad, ja tā tiešām rāda uz `.AppImage` failu.
- **Testi:** 6 jauni testi atjauninājuma lejupielādei (nepareiza kontrolsumma, sveši serveri, pārvirzīšana, nedroši failu nosaukumi).

## [0.8.3] – 2026-12-19

### Pievienots – Idlošanas mērķis “cena par stundu”
- **Jauns mērķis katrai spēlei:** viena fiksēta mērķa spēles laika vietā katra spēle var darboties, līdz tās cena par stundu sasniedz mērķi (Iestatījumi › Mērķis). Noklusējuma mērķis ir 0,00 €: spēle darbojas, līdz cena ÷ stundas noapaļojas līdz 0,00 € (zem 0,005 €), piem., 0,49 € → 98 h, 1,79 € → 358 h. Augšējā robeža pēc izvēles pasargā no tūkstošiem stundu dārgām spēlēm. Bezmaksas spēles un spēles bez cenas tiek izlaistas.
- **Četri cenu avoti:** parastā Steam cena (noklusējums), pašreizējā cena ar atlaidi, visu laiku zemākā Steam cena (IsThereAnyDeal, vajag savu bezmaksas atslēgu; bez tās tiek lietota parastā cena) vai tikai jūsu pašu cenas. Veikala cenas nāk bez API atslēgas un uz dienu tiek glabātas failā `prices_cache.json`.
- **Savas cenas:** labais klikšķis uz spēles › *Iestatīt savu cenu* vai CSV imports (`AppID;price` vai `name;price`). Sava cena vienmēr uzvar un tiek saglabāta failā `own_prices.json`, kopīgā abām programmām. Pārskats rāda katras spēles mērķi (piem., 12,3 / 98).
- **Testi:** 8 jauni testi (`test_price_target.py`), 384 kopā.

## [0.8.2] – 2026-12-19

### Drošība – Sertifikāti no pārbaudītām bibliotēkām
- **Vairs nav pašu rakstītas kriptogrāfijas:** tālvadības atslēgu un sertifikātu tagad izveido pakotne `cryptography` (OpenSSL), nevis mūsu pašu līkņu aprēķini.
- **Jums nekas nemainās:** tie paši faili, savienotie tālruņi darbojas tālāk, pirkstu nospiedums mainās tikai tad, kad jauns sertifikāts tāpat pienākas.
- **Palaišana no pirmkoda:** `start.bat` / `start.sh` paši instalē `cryptography`, ja tās trūkst; bez tās tālvadība darbojas nešifrēta un to pasaka žurnālā.
- **Testi:** sertifikātu testi uzrakstīti no jauna (pārbaudīti ar OpenSSL), 376 kopā.

## [0.8.1] – 2026-12-19

### Mainīts – Gudrākas atlikušā laika aplēses
- **Bezmaksas pakotnes pa posmiem:** aplēse tagad atvērto sarakstu sadala gaidāmajās aktivizēšanās un ātrās izlaišanās (iemācīts no jūsu izpildēm) un sāk no īstā Steam ierobežojuma – ap 30 licencēm 90 minūtēs (≈ 20 stundā), nevis no programmas skaitītāja iestatījuma. Pēc tam tā pāriet uz jūsu izmērīto ātrumu; pēdējās dienas skaitās vairāk nekā senākas.
- **Dienas ritms:** programma iemācās, kurās stundās tā tiešām darbojas. Beigu laiks tagad ir īsts kalendāra datums, nevis “ja dators nekad negulētu”.
- **Izskaidrots, novietojot peli:** uzvirziet peli uz atlikušā laika kartītes, lai redzētu katru posmu: atvērtās pakotnes, gaidāmās aktivizēšanas un izlaišanas, izmērītais ātrums, tīrais darbības laiks, jūsu ritms un reālistisks diapazons (no – līdz).
- **Spēles laiks un sasniegumi:** kamēr darbojas bezmaksas pakotnes, kartīte rāda arī, cik ilgi vēl, ieskaitot spēles, kas vēl nāk klāt. Sasniegumi no pabeigtajām spēlēm iemācās palaišanas laiku un sekundes uz sasniegumu (niecīgs lineārs modelis – viens mākslīgais neirons).
- **Kopīgs mācīšanās fails:** abas programmas tagad lasa un raksta vienu `eta_stats.json` (2. versija) un patur viena otras datus.
- **Testi:** 5 jauni testi, 376 kopā.

## [0.8.0] – 2026-12-19

### Pievienots – Bibliotēkas sakārtošana pēc izvēles, gudrāka bezmaksas licenču tīrīšana
- **Sakārtot kolekcijas (pēc izvēles):** jauna poga iestatījumos izveido papildu Steam kolekcijas pēc kārtulām, ko atzīmējat: veikala galvenais žanrs, spēles laiks (nekad / zem 1 h / 1–10 h / virs 10 h), instalēts šajā datorā, bezmaksas licences / programmas un 100 % sasniegumu. Pēc noklusējuma nenotiek nekas. Jūsu pašu kolekcijas un kārtība nekad netiek aiztiktas: programma raksta un noņem tikai kolekcijas, ko izveidojusi pati (atzīmētas ar nosaukuma priedēkli). Steam ir jābūt aizvērtam, katra rakstīšana vispirms izveido rezerves kopiju, un *Atjaunot rezerves kopiju* to atliek atpakaļ.
- **Bezmaksas licenču tīrīšana zina, kas pakotne ir:** jauna kolonna *Veids* (spēle, demoversija, DLC, programmatūra, cits) un kolonna *Sasniegumi*, nolasītas Steam veikalā un uz 30 dienām glabātas kešatmiņā, plus veida filtrs, piem., tikai *Demoversija*.
- **Spēles ar sasniegumiem ir aizsargātas:** *aizsargāt spēles ar sasniegumiem* pēc noklusējuma ir ieslēgts. Tādas licences ir pelēkas, tās nevar atlasīt, un noņemot tās tiek izlaistas, tāpēc bezmaksas spēles ar sasniegumiem paliek, bet demoversijas var aiziet.
- **Testi:** 12 jauni testi (`test_collections_tidy.py, test_license_cleanup.py`), 371 kopā.

## [0.7.9] – 2026-12-19

### Labots – Darbojošos spēļu stundas rādītas par augstu
- **Darbojošos spēļu stundas:** kamēr spēle idloja, pārskats visu izpildes laiku pieskaitīja Steam skaitlim. Bet bibliotēka tiek atsvaidzināta ik pēc dažām minūtēm, un Steam skaitlis daļu izpildes jau satur – tāpēc izpilde tika pieskaitīta divreiz. Spēle rādīja, piem., 30,8 / 26 h, kaut gan īstenībā tai bija 25,9 h, un izskatījās, ka apstāšanās pie mērķa nedarbojas. Pati apstāšanās vienmēr bija pareiza (katra spēle darbojas tikai līdz mērķim + 6 min). Tagad saraksts rāda *stundas sākumā + nostrādātais laiks* (Steam skaitlis uzvar tikai tad, ja ir lielāks).
- **Testi:** 3 jauni testi (`test_live_hours.py`), 348 kopā.

## [0.7.8] – 2026-12-19

### Pievienots – Saglabājumu pārvaldnieks
- **Saglabājumi:** jauna poga iestatījumos uzskaita katru spēli ar Steam mākoņa saglabājumiem šajā datorā (faili, lielums, pēdējā izmaiņa). Dublējiet atlasītās vai visas spēles kā ZIP failus izvēlētā rezerves kopiju mapē, paturiet katrai spēlei jaunākās N un atjaunojiet jebkuru kopiju. Lai saglabājumus pārnestu uz citu datoru, nokopējiet rezerves kopiju mapi, izvēlieties to tur un atjaunojiet. Abas programmas lieto vienu ZIP formātu.
- **Droša atjaunošana:** pirms katras atjaunošanas vispirms tiek dublēti pašreizējie faili (šīs drošības kopijas nekad netiek iztīrītas), faili, kuru kopijā nav, tiek likti mierā, nedroši ceļi ZIP failā tiek noraidīti, un programma brīdina, ja Steam vēl darbojas.
- **Labots:** poga *Atvērt* blakus datu mapei kopš v0.7.6 rādīja diska vietas pogas tekstu.
- **Testi:** 12 jauni testi (`test_savegames.py`), 345 kopā.

## [0.7.7] – 2026-12-19

### Drošība – Šifrēta tālvadība no tālruņa
- **HTTPS ar datora paša sertifikātu:** tālvadība tagad darbojas šifrēti (TLS). Programma pirmajā startā izveido savu sertifikātu; abas programmas to dala (`remote_tls_cert.pem` blakus `config.json`).
- **Piesaiste:** QR kods satur sertifikāta pirkstu nospiedumu. Tālruņa lietotne pieņem tikai šo sertifikātu, tāpēc neviens tajā pašā Wi-Fi nevar noklausīties vai izlikties par jūsu datoru. *Iestatījumi → Tālvadība no tālruņa* rāda pirkstu nospiedumu.
- **Jauns sertifikāts – izvēlaties jūs:** *nekad*, *katrā programmas palaišanas reizē* (noklusējums) vai *ik pēc X dienām/nedēļām*. Savienotie tālruņi jauno pārņem paši, aizsargāti ar noslēpumu no QR koda – vēlreiz skenēt nevajag.
- **Pārlūks:** tīmekļa tālvadība katram sertifikātam vienreiz rāda brīdinājumu (pašu izgatavots, ne no iestādes); tas ir sagaidāmi. Šifrēšanu var izslēgt.
- **Testi:** 11 jauni testi, 344 kopā.

## [0.7.6] – 2026-12-19

### Pievienots – Diska vieta un instalācijas
- **Diska vieta un instalācijas:** jauna poga iestatījumos atver logu ar katru Steam bibliotēkas mapi (brīvā vieta un aizpildījuma josla), katru instalēto spēli pēc lieluma ar pēdējo spēlēšanas datumu, pogu *Atvērt mapi* un pogu *Atinstalēt programmā Steam* (atinstalēšanu veic Steam).
- **Pārpalikumi:** ēnotāju kešatmiņa un darbnīcas faili spēlēm, kas vairs nav instalētas, un pamestas lejupielādes un pagaidu mapes ar to lielumu. Atlasītie pārpalikumi nonāk tikai atkritnē (Windows atkritne, macOS Trash, Linux atkritne) – nekad netiek dzēsti neatgriezeniski, un nekad tā nav spēles mape.
- **Testi:** 7 jauni testi (`test_storage.py`), 333 kopā.

## [0.7.5] – 2026-12-19

### Pievienots – Vēlmju saraksts un piedāvājumu signāls
- **Vēlmju saraksts:** jauna poga *Vēlmju saraksts …* bezmaksas pakotņu cilnē rāda jūsu Steam vēlmju sarakstu ar šodienas cenām, atlaidēm un katras izpārdošanas beigām – lielākā atlaide pirmā. Dubultklikšķis atver veikala lapu.
- **Piedāvājumu signāls:** iestatiet mazāko atlaidi (noklusējums 50 %) un/vai cenas robežu un to, cik bieži pārbaudīt (stundās, 0 = izslēgts). Jauni piedāvājumi katrai cenai vienreiz tiek ierakstīti žurnālā; kad izpārdošana beidzas, spēle tiek aizmirsta, tāpēc par nākamo atkal tiek ziņots (`wishlist_alerts.json`). Darbojas bez bezmaksas pakotņu pierakstīšanās – vēlmju sarakstam jābūt publiskam vai jābūt ievadītai Web API atslēgai.
- **Testi:** 8 jauni testi (`test_wishlist.py`), 326 kopā.

## [0.7.4] – 2026-12-19

### Pievienots – Aktivizēt daudz Steam atslēgu uzreiz
- **Aktivizēt atslēgas:** jauna poga *Aktivizēt atslēgas …* bezmaksas pakotņu cilnē atver logu. Ielīmējiet jebkādu tekstu (vēstuli, komplekta lapu, sarakstu) – programma tajā atrod katru Steam atslēgu un tās vienu pēc otras, ar dažu sekunžu atstarpi, aktivizē jūsu kontā, lietojot bezmaksas pakotņu pierakstīšanos.
- Katra atslēga rāda savu rezultātu (aktivizēta, jau pieder, nederīga, jau izlietota, trūkst pamatspēles, bloķēta reģionā …). Kad sasniegts Steam stundas ierobežojums, programma apstājas, un pārējās paliek *gaida*. Vēstures fails `keys_redeemed.json` atslēgas glabā tikai saīsinātas (`ABCDE-*****-*****`).
- **Testi:** 8 jauni testi (`test_key_redeem.py`), 318 kopā.

## [0.7.3] – 2026-12-19

### Pievienots – Steam paša steamclient64.dll
- **Steam paša bibliotēka:** papildus spēles `steam_api64.dll` programma tagad ar Steam var runāt arī caur Steam klienta paša `steamclient64.dll` (tāpat kā Steam Achievement Manager). Tā vienmēr atbilst jūsu Steam versijai, un nevajag nevienas instalētas spēles.
- *Automātiski* (noklusējums) turpina lietot spēles `steam_api64.dll` un uz Steam paša bibliotēku pāriet tikai tad, ja tāda nav atrasta. *Vienmēr Steam paša* (iestatījumos) to lieto katru reizi.
- **Testi:** 8 jauni testi (`test_steamclient.py`), 310 kopā.

## [0.7.2] – 2026-12-19

### Pievienots – Pauze, kamēr spēlējat pats
- **Pauze, kamēr spēlējat pats:** ik pēc 10 sekundēm programma skatās, kuras Steam programmas darbojas (Windows reģistrs, Linux registry.vdf). Ja darbojas spēle, ko šī programma nav palaidusi, spēles laiks, sasniegumi un kāršu vākšana pauzē – to spēles apstājas, un pārtrauktās ar jau nostrādāto laiku atgriežas rindas sākumā.
- Kad jūsu spēle ir aizvērta ap 20 sekundes, viss pats turpinās. Rīki, kas darbojas vienmēr (Wallpaper Engine, SteamVR, redistributables, Linux runtimes), neskaitās; citus AppID pievienojiet zem *Neskaitās kā spēlēšana*. Pēc noklusējuma ieslēgts, iestatījumos var izslēgt.
- **Testi:** 8 jauni testi (`test_play_detect.py`), 302 kopā.

## [0.7.1] – 2026-12-19

### Pievienots – Kolekcijas kāršu vākšana
- **Vākt kolekcijas kārtis:** jauna poga *Kolekcijas kārtis* spēles laika skatā nolasa jūsu nozīmīšu lapu vietnē steamcommunity.com (ar bezmaksas pakotņu cilnes pierakstīšanos) un uzskaita katru spēli, kurā vēl palikušas izkrītošas kārtis, vismazāk atlikušās pirmās.
- *Sākt vākšanu* idlo līdz N šādām spēlēm reizē (noklusējums 4), ik pēc dažām minūtēm (noklusējums 20) vēlreiz apskata nozīmīšu lapu, aptur spēles, kurām kārtis ir izkritušas, un sāk nākamās, līdz nekas vairs nav atlicis. Izslēgtās spēles tiek izlaistas; vākšana dala Steam 32 spēļu ierobežojumu ar citiem režīmiem.
- **Testi:** 10 jauni testi (`test_card_farming.py`), 294 kopā.

## [0.7.0] – 2026-12-19

### Pievienots – Bezmaksas licenču tīrīšana
- **Tīrīt bezmaksas licences:** jauna poga *Tīrīt bezmaksas licences …* bezmaksas pakotņu cilnē uzskaita jūsu Steam konta bezmaksas licences, ko Steam ļauj noņemt – to pašu sarakstu, kas ir Steam › Konts › Licences – ar meklēšanu un filtru *tikai šīs programmas aktivizētās*.
- Atlasiet rindas, apstipriniet, un tās tiek noņemtas pa vienai ar īsu pauzi. Pats no sevis nekas netiek noņemts. Noņemtās pakotnes bezmaksas pakotņu izpilde vai sargs vairs neaktivizē; atgūt kādu var tikai, kamēr tā vēl ir bez maksas.
- **Testi:** 6 jauni testi (`test_license_cleanup.py`), 289 kopā.

## [0.6.9] – 2026-12-19

### Pievienots – Sargs īslaicīgām akcijām
- **Sargs:** jauna rinda bezmaksas pakotņu cilnē ik pēc dažām stundām (cik, izvēlaties jūs, 0 = izslēgts) pajautā Steam veikalam, kurām maksas spēlēm tieši tagad ir 100 % atlaide – uz visiem laikiem bez maksas – un jaunās aktivizē pati, kamēr programma ir atvērta. Free-to-play nosaukumi tiek izlaisti.
- Tas ievēro jūsu aktivizēšanas ierobežojumu, izlaiž to, kas jums pieder, ir jau aktivizēts vai izlaists, un par atradumiem tikai ziņo, ja automātiskā aktivizēšana ir izslēgta vai neesat pierakstījies. *Pārbaudīt tagad* to palaiž uzreiz; rinda rāda nākamo un pēdējo pārbaudi. Pēc noklusējuma izslēgts; abas programmas dala failu free_watch.json.
- **Testi:** 7 jauni testi (`test_free_watch.py`), 283 kopā.

## [0.6.8] – 2026-12-19

### Pievienots – Dabiska sasniegumu atbloķēšana
- **Atbloķēt dabiski:** jauns slēdzis iestatījumos vispirms atbloķē biežākos sasniegumus – sakārtotus pēc tā, cik spēlētājiem pasaulē tie ir –, tāpēc jūsu profils pildās tā, kā tas būtu īstam spēlētājam, nevis spēles iekšējā secībā.
- **Nejaušas pauzes:** blakus laukam *Atstarpe* tagad ir lauks *līdz*. Ja tas ir lielāks par atstarpi, katra pauze starp diviem sasniegumiem ir nejauša ilguma starp tiem (piem., 5–30 minūtes). Priekšskatījums un apstiprinājums to pasaka. Abi pēc noklusējuma ir izslēgti; vecā uzvedība paliek tāda pati.
- **Testi:** 4 jauni testi (`test_natural_unlock.py`), 276 kopā.

## [0.6.7] – 2026-12-19

### Pievienots – Sasniegumu skats katrai spēlei (atbloķēt vai bloķēt atsevišķus sasniegumus)
- **Labais klikšķis uz spēles → Rādīt sasniegumus:** logs uzskaita katru šīs spēles sasniegumu ar stāvokli, aprakstu, jūsu atbloķēšanas datumu un to, cik spēlētājiem pasaulē tas ir. Ar meklēšanu un filtru *Visi / Atbloķētie / Bloķētie*. Teksti nāk jūsu Steam klienta valodā.
- **Atbloķējiet vai atkal bloķējiet tieši to, ko atlasāt** – ar apstiprinājumu, uzreiz saglabāts platformā Steam. Bloķēšana atpakaļ (kā Steam Achievement Manager) noņem arī atbloķēšanas datumu. Aizsargātie 🔒 sasniegumi (tos drīkst mainīt tikai spēles serveris) tiek izlaisti. Automātiskās izpildes sasniegumus pašas joprojām nekad neaiztiek.
- **Kā tas darbojas:** fona procesam ir divi jauni režīmi, `--list-achievements` un `--unlock` / `--lock` ar sasniegumu nosaukumiem; Steam, kamēr tas lasa vai saglabā, spēli dažas sekundes rāda kā darbojošos.
- **Testi:** 8 jauni testi (`test_achievement_view.py`), 272 kopā.

## [0.6.6] – 2026-12-19

### Pievienots – Bezmaksas pakotnes: tikai akcijas, demoversijas tiešām izslēgtas
- **Tikai akcijas (−100 %):** jauns filtrs izlaiž spēles, kas vienmēr ir bez maksas (free-to-play), un atstāj tikai īslaicīgas akcijas – tās, kas pēc aktivizēšanas jums paliek uz visiem laikiem. Programma tieši pirms aktivizēšanas pajautā Steam veikalam (atbildes nedēļu tiek glabātas failā `appdetails_cache.json`).
- **Demoversijas tiešām izslēgtas:** ja *Demoversijas* ir izslēgts, demoversijas, kas izsprūk cauri Steam meklēšanai, tagad tiek atpazītas pēc veikala datiem un arī izlaistas. Abi filtri pakotnes tikai paslēpj un nekad nesaglabā kā izlaistas, tāpēc izslēdzot viss atgriežas.
- **Testi:** 5 jauni testi (`test_cost_filter.py`), 264 kopā.

## [0.6.4] – 2026-12-19

### Drošība – Steam pierakstīšanās sīkfaili Windows akreditācijas datu pārvaldniekā
- **Vairs nav sīkfailu atklātā tekstā:** sistēmā Windows abi bezmaksas pakotņu Steam sīkfaili (`sessionid`, `steamLoginSecure`) tagad dzīvo Windows akreditācijas datu pārvaldniekā (*Vadības panelis › Akreditācijas datu pārvaldnieks › Windows akreditācijas dati*, ieraksts `SteamIdleAutomation/FreePackagesCookies`), šifrēti ar jūsu Windows pierakstīšanos. `config.json` patur tikai tukšus laukus, tāpēc nokopēta vai sinhronizēta datu mape vairs nenes līdzi jūsu Steam pierakstīšanos.
- **Pārvākti automātiski:** sīkfaili, ko vecāka versija atstājusi failā `config.json`, nākamajā startā tiek pārvākti un no faila izņemti. Abas programmas ierakstu dala, tāpēc pietiek pierakstīties vienreiz. Izslēdzot sīkfailu saglabāšanu, tas tiek izdzēsts. macOS un Linux pagaidām patur veco uzvedību.
- **Testi:** 7 jauni testi (`test_credstore.py`), 259 kopā.

## [0.6.3] – 2026-12-19

### Pievienots – Aizsargātie sasniegumi un atdošanas aizsardzība
- **Aizsargātie sasniegumi tiek izlaisti:** dažus sasniegumus var piešķirt tikai spēles serveris (Steam Achievement Manager tos sauc par *protected*). Programma tos nolasa Steam vietējā kešatmiņā (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), vairs nemēģina tos atbloķēt un spēli skaita par pabeigtu, kad palikuši tikai aizsargātie. Saraksts tos rāda kā `🔒 n`.
- **Atdošanas aizsardzība:** Steam naudu par spēli atdod 14 dienu laikā pēc pirkuma, ja nospēlēts mazāk par 2 stundām. Spēles, ko programma redz pirmo reizi, tagad tiek liktas mierā, līdz pagājušas 14 dienas vai sasniegtas 2 stundas, tāpēc idlošana nekad neapēd jūsu atdošanas termiņu. Programma atceras, kad katru spēli ieraudzīja pirmo reizi (`first_seen.json`, kopīgs abām programmām); pašā pirmajā startā katra spēle skaitās veca, tāpēc nekas netiek aizturēts. Bezmaksas licences neskaitās, un spēli joprojām var sākt ar roku. Iestatījums: *Atdošanas aizsardzība* (ieslēgta), dienas un stundas ir maināmas.
- **Testi:** 8 jauni testi (`test_refund_protected.py`), 252 kopā.

## [0.6.2] – 2026-12-19

### Pievienots – Bezmaksas pakotnes: pārbaudes pirms aktivizēšanas
- **Piederošās spēles tieši no jūsu Steam konta:** viens pieprasījums Steam (`/dynamicstore/userdata`) uzskaita katru jums piederošo programmu un pakotni, kā arī jūsu vēlmju sarakstu un ignorēto sarakstu. Pakotnes, kas jums jau ir, vairs pat netiek mēģinātas. Iestatījums: piederošais no Steam konta (ieslēgts).
- **Iepriekšēja pārbaude:** pirms aktivizēšanas programma Steam veikalam pajautā, vai pakotne ir DLC vai skaņu celiņš, kura pamatspēle jums nepieder, vai jūsu kontam nav veikala lapas (reģiona bloķējums, izņemts). Tādas uzreiz tiek izlaistas un saglabātas ar iemeslu, tāpēc tās nemaksā nevienu no ~30 aktivizēšanām 90 minūtēs. Atbildes nedēļu tiek glabātas kešatmiņā (`appdetails_cache.json`). Iestatījums: *Iepriekšēja pārbaude* (ieslēgta).
- **Jauni filtri:** *Izlaist ignorētās spēles* (ieslēgts) un *Tikai vēlmju saraksts* (izslēgts). Tie pakotnes tikai paslēpj un nesaglabā kā izlaistas, tāpēc izslēdzot viss atgriežas.
- **Testi:** 9 jauni testi (`test_store_userdata.py`), 244 kopā.

## [0.6.1] – 2026-12-19

### Pievienots – Pārnēsājamās versijas sistēmām Linux un macOS
- **Linux AppImage:** katram laidienam tagad ir `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` un `…-linux-arm64-Portable.AppImage` – viens fails, `chmod +x`, dubultklikšķis. Nekas netiek instalēts; `.tar.gz` un `.deb` paliek kā līdz šim.
- **macOS pārnēsājamais ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` satur to pašu ad hoc parakstīto `SteamIdleAutomation.app`, kas ir failā `.dmg`, un īsu piezīmi *First Launch*. Izpakojiet, turiet, kur vēlaties, palaidiet (pirmo reizi: labais klikšķis → *Open*).
- **Datu mape blakus AppImage:** AppImage darbojas no pagaidu mapes, kas katrā startā mainās. Programma par savu mapi tagad lieto mapi, kurā ir `.AppImage` fails, tāpēc *Datu mape → Blakus programmai* un blakus nolikts `libsteam_api.so` darbojas.
- **Pārbaudīts katrā izmaiņu pieprasījumā:** jauna pārbaude uzbūvē un izmēģina AppImage (x86_64 + ARM64) un macOS ZIP. 4 jauni testi (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Labots – Bezmaksas pakotnes: īstais Steam ierobežojums un skaidri kļūdu ziņojumi
- **Vairs nav atkārtotas pierakstīšanās cikla:** HTTP 403 no Steam tagad nozīmē *šī pakotne jūsu kontam ir bloķēta* (reģiona bloķējums vai izņemta), nevis *neesat pierakstījies*. Agrāk viena tāda pakotne (piem., SubID 105502) lika programmai pierakstīšanos atjaunot tūkstošiem reižu. Avārijas bremze norisi aptur arī pēc 3 sesijas atjaunošanām 10 minūtēs.
- **Īstais Steam ierobežojums:** ap 30 bezmaksas licencēm 90 minūtēs, nevis 50 stundā. Programma skaita savas aktivizēšanas (kopīgi abām programmām) un pati pauzē, pirms Steam atsaka. Iestatījumi: *Steam ierobežojums: ne vairāk aktivizēšanu* un *ik (min)*, 0 = izslēgts, brīvi maināmi. Jaunas instalācijas sāk ar 30 / 90; esošās patur 50 / 60, līdz to maināt.
- **Visi 84 Steam rezultātu kodi:** katra atbilde vispirms tiek sakārtota pēc sava numura (pieder, ierobežojums, trūkst pamatspēles, nav pieejams, īslaicīgi, konts), un piezīmju kolonna rāda Steam ziņojumu programmas valodā – vārdu pa vārdam, ja Steam atsūta kļūdas lapu. Pakotnes, kurām vajag pamatspēli vai kas ir bloķētas reģionā, tiek izlaistas uzreiz, nevis mēģinātas vēlreiz.
- **Mazāks žurnāls:** pēc 10 MB žurnāla fails tiek pārsaukts par `.1` (tiek paturēti ne vairāk kā 3 veci faili).
- **Žurnāla robežas pēc jūsu izvēles (cilne “Žurnāls”):** daliet žurnālu pie jebkura lieluma vai nekad, paturiet jebkuru veco daļu skaitu (0 = visas, vecākā aiziet pirmā). Norāde paskaidro, ka bez dalīšanas nekas netiek dzēsts automātiski un vietu atbrīvo tikai faila iztukšošana. Tā tagad noņem arī vecās daļas; žurnāla līmenis no iestatījumiem pārvākts uz cilni “Žurnāls”.
- **Testi:** 21 jauni testi (`test_claim_limits.py`), 231 kopā.

## [0.5.9] – 2026-12-18

### Pievienots – meklēšanas lauks katrā kolonnā
- **Meklēšana katrā kolonnā:** katrai tabulai tieši pie kolonnu virsrakstiem tagad ir meklēšanas lauku rinda – rakstiet laukā *Nosaukums*, *AppID*, *Spēles laiks*, *Statuss* …, un paliek tikai atbilstošās rindas. Vairāki lauki darbojas kopā.
- **Maza meklēšanas valoda:** parasts teksts (lielie burti un vārdu secība nav svarīgi), `!demo` paslēpj atbilstošos, `>20`, `<5`, `>=`, `<=`, `=` un `5..10` salīdzina pirmo skaitli šūnā (stundas, %, sasniegumi), `a | b` atrod vienu vai otru. *Esc* lauku iztukšo; aktīvie lauki ir izcelti.
- **Kur:** bibliotēkas tabulā (⏱ Spēles laiks / 🏆 Sasniegumi) un 🎁 Bezmaksas pakotnes tabulā. Darbojošās spēles turpina atjaunoties, kamēr filtrs ir iestatīts; kolonna *#* patur vietu pilnajā sarakstā.
- **Testi:** 10 jauni testi (`test_column_filter.py`), 209 kopā.

## [0.5.8] – 2026-12-18

### Pievienots – Kopīgais instalētājs sistēmai Windows
- **Viens instalētājs abām programmām:** jaunais `SteamIdleAutomation-v…-Combo-Setup.exe` vienā piegājienā instalē Python/Tkinter un Flutter/Dart. Katrai programmai joprojām ir savs nosaukums, mape, ieraksts izvēlnē “Sākt”, atinstalētājs un atjauninājumu pārbaude – kopīgais instalētājs tikai klusi palaiž abus parastos vienu pēc otra.
- **Arī atjauninātājs:** palaists vēlreiz, tas atjaunina jau instalētās programmas to esošajā mapē un tam pašam lietotājam vai lietotājiem. Lapa *Gatavs* rāda, kas notiks, piem., *atjaunināt 0.5.7 → 0.5.8* vai *jauna instalācija*.
- **Izvēlieties:** abas ir atzīmētas; noņemiet ķeksīti tai, ko nevēlaties. Darbvirsmas ikonas un palaišana pēc instalēšanas ir pēc izvēles.
- **Katrs instalētājs ir arī atjauninātājs:** Python/Tkinter un Flutter/Dart instalētāji tagad pamana esošu instalāciju un pajautā tikai vajadzīgo – vairs nav licences, mapes, izvēlnes “Sākt” un uzdevumu lapu. Tie patur mapi, īsceļus un instalēšanas veidu, aizver darbojošos programmu un pirms atjaunināšanas uz vietas rāda *Atjaunināt 0.5.7 → 0.5.8*. Iestatījumi un progress paliek.
- **Pārbaudīts katrā izmaiņu pieprasījumā:** Windows tests uzbūvē kopīgo instalētāju ar aizstājējiem, palaiž to divreiz (instalēt, atjaunināt) un pārbauda, vai ir divas atsevišķas programmas divās mapēs.

## [0.5.7] – 2026-12-18

### Pievienots – Tālvadība no tālruņa
- **Vadība no tālruņa:** *Iestatījumi → Tālvadība no tālruņa*. Ieslēdziet to, noskenējiet QR kodu, un tālruņa pārlūks rāda pārskatu: progresu, atlikušo laiku, darbojošās spēles un sākt/apturēt pie ⏱ Spēles laiks, 🏆 Sasniegumi un 🎁 Bezmaksas pakotnes.
- **Kā lietotne sākuma ekrānā:** iPhone *Kopīgot → Pievienot sākuma ekrānam*, Android *Instalēt lietotni*. Tumšs Steam izskats, angļu un vācu valodā.
- **Saraksti un atsevišķas spēles:** spēles laiks, sasniegumi un bezmaksas pakotnes ar meklēšanu un filtriem; sāciet vai apturiet vienu spēli ar pieskārienu; mainiet vienlaicīgo spēļu skaitu; lasiet žurnālu.
- **Paziņojumi:** izpilde sākta, pabeigta vai apturēta, spēle sasniegusi mērķi, pakotnes pievienotas.
- **Droši:** pēc noklusējuma izslēgts. Katram pieprasījumam vajag 8 zīmju savienošanas kodu; 10 nepareizi kodi adresi bloķē uz minūti; *Jauns kods* atvieno visus tālruņus. Sasniegumi sākas tikai pēc apstiprinājuma tālrunī. Ceļā: Tailscale.
- **Viena tālvadība abām programmām:** Python/Tkinter un Flutter/Dart piedāvā vienu un to pašu lapu un vienu un to pašu API.
- **Gatava īstai lietotnei:** dokumentēts API ar versijām (`docs/REMOTE_API.md`) ar spēju sarakstu, notikumu plūsmu push paziņojumiem un QR formātu, ko lietotne var nolasīt.
- **Testi:** 13 jauni testi (`test_remote_server.py`), 191 kopā.

## [0.5.6] – 2026-12-18

### Labots – Viens saraksts sākšanas secībā un statusa cilnes sasniegumiem
- **Sākumā vairs nav slēptu spēļu:** ar mērķa spēles laiku par to, kas ir pabeigts, lemj tikai īstās Steam stundas. Spēles, kas no agrākas izpildes bija failā `done.json`, rādījās kā atlikušās, bet sākot tika klusi izlaistas (piemēram, 30 spēles ar 25.x no 26 h).
- **Viens saraksts, apstrādāts no augšas uz leju:** pie ⏱ Spēles laiks darbojošās, gaidošās un atlikušās spēles dala vienu sarakstu izvēlētajā secībā. Darbojoša spēle vairs neielec blokā augšā; tā stāv tur, kur to noliek tās stundas, un kāpj tiešraidē.
- **Sasniegumu cilnes:** *Visas / Atlikušie / Gatavs / Pārbaudītās – aizsargātas / Izlaistās* virs tabulas, tāpat kā bezmaksas pakotņu cilnes. Tās aizstāj atsevišķo logu *Rādīt sarakstu*.
- **Bezmaksas pakotnes:** saite *Izlaistās* atver cilni *Izlaistās*, nevis atsevišķu logu; poga noraidīto mēģināšanai vēlreiz ir blakus cilnēm.
- **Testi:** 178 kopā.

## [0.5.5] – 2026-12-18

### Pievienots un labots – Spēles laika secība un uzticama apstāšanās pie mērķa
- **Secība pie ⏱ Spēles laiks:** jauns lauks *Secība* virs tabulas: *vispirms vismazāk atlikušā laika* (noklusējums – mērķim tuvākās spēles sākas pirmās), *vispirms visvairāk atlikušā laika*, *nosaukums A → Z / Z → A* un *nejauši* (ar pogu jaunai sajaukšanai). Tas vienādi sakārto tabulu un sākšanas rindu un tiek saglabāts kā `playtime_order`.
- **Gaidošās spēles rādās īstajā sākšanas secībā:** tabula tās uzskaitīja pēc nosaukuma, tāpēc nākamās spēles izskatījās nejaušas. Nākamā spēle tagad vienmēr ir augšā.
- **Jaunas spēles patur secību:** automātiskajā atsvaidzināšanā atrastās spēles iekļaujas izvēlētajā secībā, nevis tiek pievienotas beigās.
- **Nekad pāri mērķim:** gaidošās spēles katrā atsvaidzināšanā dabū jaunāko spēles laiku, tāpēc spēle, kam laiks krājies citur, netiek sākta vēlreiz ar veco, pārāk garo atlikušo laiku. Spēles, kas mērķi jau sasniegušas, tiek izmestas un nekad netiek sāktas.
- **Testi:** 12 jauni testi (`test_playtime_order.py`), 175 kopā.

## [0.5.4] – 2026-12-18

### Labots – atkal tiek atrasta visa bibliotēka (1500+ nosaukumi, nevis ~600)
- **Jauns Steam kešatmiņas formāts:** jaunākie Steam klienti vietējo programmu sarakstu vairs netur vienā failā (`appcache/appinfo.vdf`), bet 256 mazos failos (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Programma šo formātu nepazina, vietējos nosaukumus neatrada un rādīja tikai to, ko atgriež Steam Web API (ap 600 piederošu un spēlētu spēļu). Bezmaksas licences, nespēlētas free-to-play spēles, rīki un programmatūra no vietējā Steam klienta ir atpakaļ.
- Vecāki Steam klienti ar vienu failu darbojas tāpat.
- **Testi:** 2 jauni testi, 163 kopā.

## [0.5.3] – 2026-12-18

### Pievienots – atsevišķa programma ar savu nosaukumu, izmaiņu žurnālu un atjauninājumu pārbaudi
- **Skaidrs nosaukums visur:** loga virsraksts, Windows *Programmas un līdzekļi*, izvēlne “Sākt” un darbvirsmas īsceļš tagad saka *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Vecie īsceļi ar nosaukumu *(Python)* atjauninot tiek nomainīti.
- **Savs izmaiņu žurnāls:** šis fails. Flutter/Dart programmai ir savs (`CHANGELOG-Flutter.md`).
- **Atjauninājumu pārbaude:** startā programma meklē jaunāku laidienu un rāda tikai šīs programmas izmaiņas. *Atjaunināt tagad* lejupielādē un palaiž tās pašas instalētāju; pārnēsājamās kopijas atver lejupielāžu lapu. Iestatījumi: meklēt jaunāku versiju startā un meklēt atjauninājumus tagad.
- **Jauni failu nosaukumi:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Testi:** 7 jauni testi (`test_updater.py`), 161 kopā.

## [0.5.2] – 2026-12-16

### Labots – tīras Windows pakotnes, īsti sasniegumu skaiti un pareizais versijas numurs
- **Python un Flutter vairs nepārraksta viens otru:** abi Windows instalētāji lietoja vienu AppId, mapi un īsceļa nosaukumu, tāpēc, instalējot vienu, tika nomainīts otrs, un īsceļš varēja palaist nepareizo programmu. Python izdevumam tagad ir savs AppId, mape un īsceļš *Steam Idle Automation (Python)*; Flutter izdevums instalējas kā *Steam Idle Automation (Flutter)* un no savas mapes iztīra vecās Python atliekas.
- **Skaidri failu nosaukumi:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` un `…-Python-Portable.exe`.
- **Sasniegumu skaiti ielādējas visai bibliotēkai:** Flutter programma Steam vaicāja par katru spēli atsevišķi (ap 1800 pieprasījumu uzreiz); Steam lielāko daļu piebremzēja, un tās spēles palika *atvērtas (?)*. Tagad tā vienā pieprasījumā vaicā par 100 spēlēm, tāpat kā Python programma, piebremzētos pieprasījumus atkārto ar augošām pauzēm, un spēles bez sasniegumiem (serveri, rīki) tiek atpazītas kā tādas.
- **Pareiza versija visur:** loga virsraksts un sānjosla rādīja fiksētu *v2.2* / *v2.3*; versija tagad nāk no vienas konstantes.
- **Testi:** 2 jauni Flutter testi (`ach_counts_test.dart`), 43 kopā.

## [0.5.0] – 2026-12-15

### Pievienots – Python programma: saraksta secība, statusa cilnes un klikšķināmas kartītes bezmaksas pakotnēm
- **Saraksta secība** ar tām pašām 8 izvēlēm kā Flutter programmā: sasniegumi (visvairāk/vismazāk pirmie), nosaukums A–Z / Z–A, AppID (jaunākie/vecākie pirmie), statuss un nejauši. Tā tikai pārkārto jau ielādēto – bez jaunas veikala skenēšanas.
- **Statusa cilnes** virs bezmaksas pakotņu tabulas: *Visas*, *Atvērtās*, *Pievienotās* un *Izlaistās*, katra ar savu skaitu.
- **Klikšķināmas kartītes:** atrasto skaits rāda visas, *Pievienotas* aizved pie pievienotajām, *Atlikušais laiks* pie atvērtajām.
- **Atsevišķa veikala skenēšanas secība** (atbilstība, jaunākie, labākās atsauksmes), saglabāta kā `free_store_sort_by`. Vecie iestatījumi pārvācas automātiski, tāpēc abas programmas `free_sort_by` tagad lasa vienādi (saraksta secība).
- **Saglabājot paliek otras programmas iestatījumi:** Python programma, saglabājot `config.json`, vairs neizmet atslēgas, ko pazīst tikai Flutter programma.
- **Testi:** 8 jauni testi (`test_free_view.py`), 154 Python testi kopā.

## [0.4.1] – 2026-12-14

### Labots
- **Maksimizēta loga aizvēršanas pogas klikšķis cauri logam sistēmā Windows 10/11 ar HiDPI un vairākiem monitoriem (`src/steam_idle/app.py`):**
  - Pirms `tk.Tk()` izveides ieslēgta Windows **Per-Monitor V2 DPI atpazīšana** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` ar rezerves ceļu), un loga izmēri un tabulas rindu augstumi kārtīgi mērogoti ar `get_ui_scale()`. Tas novērš Windows 10/11 neatbilstību jauktos DPI, kad klikšķis uz maksimizēta loga augšējās labās **X** pogas varēja iziet cauri un aizvērt maksimizētu logu aiz tā (piem., pārlūku), un saskarne ir asa arī 4K/HiDPI ekrānos.
  - Pievienota aizsardzība pret atkārtotu ieeju (`_closing`) un par 50 ms atlikts `root.destroy()` funkcijā `on_close()`, lai Windows vienmēr pabeigtu `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` notikumu ciklu mūsu logā, pirms to noņem.

## [0.4.0] – 2026-12-14

### Pievienots un uzlabots
- **Bezmaksas pakotnes → Spēles laiks un Sasniegumi reāllaikā (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Katra pakotne, ko sekmīgi aktivizējis pavediens **🎁 Bezmaksas pakotnes** – vai nu nepārtrauktajā norisē, agrā atpūtas beigu izmēģinājumā, vai ar labo klikšķi uz vienas pakotnes – tagad tiek **uzreiz reāllaikā (0 ms)** ielikta tieši `self.games` un abās pārskata tabulās **⏱ Spēles laiks** un **🏆 Sasniegumi**, rādītājos un atlikušajos laikos (arī tad, ja spēles laiks/sasniegumi nestrādā, negaidot pārlādi ar roku vai Steam Web API kešatmiņu).
  - Darbojošies plānotāji **⏱ Spēles laiks** un **🏆 Sasniegumi** tikko aktivizēto spēli saņem tieši savās rindās (ievērojot aktīvo sasniegumu secību); plānotāji stāvoklī **⏸ Gaidstāve** pamostas automātiski pēc īsas 2,5 s pauzes, lai vietējais Steam klients jauno licenci būtu reģistrējis pirms `SteamAPI_Init`.
  - `_merge_live_library()` patur tikko ieliktās spēles arī tad, ja Steam Web API atbildes kavējas, tāpēc nupat aktivizēta spēle nekad nepazūd, un importi tikai ar SubID automātiski ieplāno bibliotēkas saskaņošanu fonā.

## [0.3.9] – 2026-12-14

### Pievienots un uzlabots
- **Tumša Windows 10/11 virsraksta josla, kas paliek tumša arī bez fokusa (`src/steam_idle/app.py`):**
  - Galvenajam logam un katram dialogam (`tk.Toplevel`) piešķirti Windows DWM atribūti (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`), tāpēc pazūd spilgti baltā augšējā josla, kad logs zaudē fokusu.
- **Tīra izvēle nolaižamajos sarakstos bez palikuša zila izcēluma (`src/steam_idle/app.py`):**
  - `TCombobox` `selectbackground` / `selectforeground` pieskaņoti tumšajam lauku izskatam, un teksta atlase pēc `<<ComboboxSelected>>` automātiski tiek notīrīta katrā nolaižamajā sarakstā (sasniegumu secība, bezmaksas pakotņu kārtošana, iestatījumi, Debug līmenis utt.).
- **Viena ieraksta sākšana un aktivizēšana ar labo klikšķi visos 3 režīmos (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Spēles laiks:** labais klikšķis uz jebkuras spēles → **▶ Idlot šo spēli tagad** (sāk izpildi ar vienu spēli vai pavirza to aktīvās spēles laika rindas pašā priekšā ar `enqueue_games(..., front=True)`).
  - **🏆 Sasniegumi:** labais klikšķis uz jebkuras spēles → **🏆 Atbloķēt šīs spēles sasniegumus tagad** (sāk uzreiz vai pavirza aktīvās sasniegumu rindas priekšā).
  - **🎁 Bezmaksas pakotnes:** labais klikšķis uz jebkuras pakotnes → **➕ Aktivizēt šo pakotni tagad** (vajadzības gadījumā noskaidro SubID, aktivizē tieši fonā, atjaunina dzīvo tabulu un `claimed_free.json` un pamodina darbojošos spēles laiku/sasniegumus).

## [0.3.8] – 2026-12-14

### Pievienots – Pirmais stabilais laidiens visām platformām (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 un ARM64)
- **Pilns atbalsts macOS Apple Silicon (ARM64) un Linux (x86_64 + ARM64):**
  - **Steamworks meklēšana visās platformās (`src/steam_idle/steamworks.py`):** automātiski atrod un pārbauda Steamworks bibliotēkas, kas atbilst sistēmai un procesora arhitektūrai – **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (kārtīgi ieejot `.app` un Unity `.bundle` kokos) un **Linux** ELF64 (`x86_64` un `aarch64`) `libsteam_api.so`.
  - **Steam mapes, konfigurācija un tīrīšana visās platformās (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Automātiski atrod Steam sistēmā **macOS** (`~/Library/Application Support/Steam`) un **Linux** (parastās instalācijas `~/.steam/steam`, `~/.local/share/Steam`, kā arī **Flatpak** un **Snap**).
    - Sistēmai atbilstoši konfigurācijas ceļi (`~/Library/Application Support/Steam Idle Automation` sistēmā macOS, `$XDG_CONFIG_HOME/steam-idle-automation` sistēmā Linux, `app_dir()`, kas pazīst macOS `.app` saini).
    - Steam klienta noteikšana visās platformās (`pgrep`) un saudzīga **Steam restartēšana** sistēmā macOS (`Steam.app`) un Linux (parastā un Flatpak).
    - Paplašināta Chromium/Chrome/Edge/Brave/Vivaldi atrašana mini pārlūkam sistēmās macOS un Linux un droša novecojušu profilu tīrīšana POSIX vidē.
  - **Noslīpēta Tkinter saskarne sistēmās macOS un Linux (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Labais klikšķis sistēmā macOS (`<Button-2>` un `Ctrl+Click`), plūstoša ritināšana ar macOS skārienpaliktni un visur Linux X11 peles ritenītis ar `<Button-4>`/`<Button-5>`, sistēmai piemēroti fonti, PNG loga ikonas (`root.iconphoto`), no platformas neatkarīgi `dll_missing` ziņojumi un izpildāms `start.sh` palaišanai no pirmkoda.
- **Automātiska pakotņu veidošana vairākām platformām un CI 4 sistēmās (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Ikonu ģenerators tikai ar standarta bibliotēku, kas izveido `assets/icon.ico`, `assets/icon.png` (256×256) un Apple `assets/icon.icns` (16–512 px).
  - Katrs laidiens tagad uzbūvē, izmēģina un publicē **8 failus** 4 GitHub Actions datoros (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` un `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad hoc parakstīts `.app` sainis + saite uz `Applications` + piezīme par pirmo palaišanu)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (pārnēsājama + `install.sh` / `uninstall.sh` / `.desktop`) un `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (pārnēsājama + `install.sh` / `uninstall.sh` / `.desktop`) un `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **Pirmkoda ZIP un GHCR pakotne:** `steam-idle-automation-0.3.8.zip` un `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Labots
- **Sasniegumu tabula un sākšanas rinda tagad sakrīt 1:1 (nekas nelēkā, nospiežot “Sākt”) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Agrāk spēles, kas jau bija saglabātas failā `achievements_done.json`, bet kurām vēl bija palikuši servera aizsargāti / DLC sasniegumi (piem., `244 / 1001`), pirms klikšķa uz “Sākt” tabulas **🏆 Sasniegumi** augšā joprojām rādījās kā **`○ open`** – bet sākot tika izlaistas, tāpēc viss saraksts pārlēca uz pavisam citām spēlēm un apturot atlēca atpakaļ.
  - Šie jau apstrādātie nosaukumi tagad dabū savu skaidru stāvokli **`✔ checked (protected)`** (`ROW_CHECKED`) tieši zem īsti atlikušajiem, tāpēc pirms sākšanas rādītās atlikušās rindas ar `select_achievement_games()` sakrīt 1:1 (tieši izvēlētajā secībā) un sākot vai apturot nekad nelēkā, un kartīte **Gatavs** atbilst precīzajam atlikušajam skaitam.
- **Labā klikšķa izvēlne pārskata tabulā (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Labais klikšķis uz jebkuras **`✔ checked (protected)`** / **`✔ done`** spēles pie **🏆 Sasniegumi** piedāvā **↻ Vēlreiz pārbaudīt sasniegumus** (izņem to no `achievements_done.json` un tiešraidē ieliek rindā, ja sasniegumu izpilde ir aktīva), kā arī **🌐 Atvērt Steam veikala lapu** un **📋 Kopēt AppID**.

## [0.3.6] – 2026-12-14

### Pievienotas
- **Pielāgojama sasniegumu atbloķēšanas un pārskata secība (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Jauns saraksts **Secība** tieši virs tabulas **🏆 Sasniegumi** (sinhronizēts ar **Iestatījumi → Papildinājumi**), saglabāts kā `achievements_order` failā `config.json`, ar **7 kārtošanas veidiem**:
    - **📈 Progress (vispirms tuvāk 100 %)** *(noklusējums)*
    - **🏆 Vispirms ar visvairāk sasniegumiem (daudz → maz)** – no lielākā trofeju skaita spēlē līdz mazākajam
    - **🏆 Vispirms ar vismazāk sasniegumiem (maz → daudz)**
    - **🎯 Vispirms visvairāk atvērto sasniegumu**
    - **🔤 Nosaukums (A → Z)** un **🔤 Nosaukums (Z → A)**
    - **🎲 Nejauši** – atsvaidzinot paliek nemainīgi, ar atsevišķu pogu **🔀 Sajaukt no jauna**, kas ar klikšķi izveido jaunu nejaušu secību
  - **Rindas pārkārtošana tiešraidē un precīza saskaņa ar tabulu:** mainot secību (vai nospiežot **🔀 Sajaukt no jauna**), uzreiz atjaunojas pārskata tabula, rindas priekšskatījums un jebkura **pašlaik darbojošās** sasniegumu rinda (`Scheduler.reorder_pending`), nepārtraucot aktīvās spēles; tikko aktivizētās vai atrastās spēles pašas iekļaujas izvēlētajā secībā, un gaidošās rindas rādās tieši izpildes secībā.

## [0.3.5] – 2026-12-14

### Labots
- **Neizdevušies nejaušie un atpūtas izmēģinājumi uzreiz atgriežas sākotnējā vietā (vairs nav iestrēgušu zaļu rindu) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Agrāk nejaušie izmēģinājumi funkcijā `run_deep_sanity_probe()` raidīja `CLAIM_CLAIMING` (pakotni zaļā krāsā piesprauda saraksta **🎁 Bezmaksas pakotnes** augšā) un neveiksmes gadījumā to neatiestatīja, tāpēc noraidītie izmēģinājumi atpūtu laikā saraksta augšā krājās bez gala.
  - Neizdevušies nejaušie izmēģinājumi (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) un neizdevušies atpūtas izmēģinājumi no kataloga dziļumiem tagad uzreiz raida `"waiting"`, un katra noraidītā pakotne atlec atpakaļ tieši savā sākotnējā vietā (`○ Waiting`), nepaliekot piesprausta augšā.
  - Novērsta sacensība starp fona procesu un saskarni funkcijā `_upsert_free_row(..., update_state=False)`, tāpēc rindā gaidošs `CLAIM_CLAIMING` zīmējums vairs nevar pārrakstīt stāvokli, ko fona process jau atiestatījis uz `"waiting"`; palikušie `CLAIM_CHECKING` / `CLAIM_CLAIMING` stāvokļi tiek notīrīti, kad pēc atpūtas atsāk vai norisi aptur.
- **Skaidrākas statusa krāsas bezmaksas pakotņu tabulā (`src/steam_idle/app.py`):**
  - **Silts dzintara tonis (`#f0b429`)** tagad apzīmē vēl notiekošus pieprasījumus (`⏳ Checking…` / `▶ Adding…`), bet **zaļais (`#a4d007`)** ir atstāts tikai pakotnēm, kas **tiešām pievienotas** (`✔ Added`) – tā notiekošie izmēģinājumi vairs neizskatās kā pievienotas pakotnes.

## [0.3.4] – 2026-12-14

### Uzlabots
- **Nejaušs izmēģinājums pa visu katalogu pret 3 un vairāk bloķētu bezmaksas pakotņu sakopojumiem (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Pirms pēc 3 Steam noraidījumiem pēc kārtas (`HTTP 500`) sākas 50/h atpūta, tagad tiek izmēģinātas līdz **2 jaunas nejaušas pakotnes** no **visa** atlikušā kataloga (katrā mēģinājumā pavisam jauna, nekad jau mēģināta).
  - Ja nejaušā pakotne izdodas (`CLAIM_OK`), ir 100 % pierādīts, ka Steam **nav** atpūtā: visas 3 neveiksmes uzreiz tiek pieskaitītas to 3× automātiskās izlaišanas robežai, un aktivizēšana turpinās bez nepatiesas atpūtas – pat ja 3, 10 vai vairāk reģionā bloķētu vai vecuma ierobežotu pakotņu stāv cita aiz citas kataloga pašā augšā (un pat ja 1. nejaušais izmēģinājums nelaimīgi trāpa vēl vienai bloķētai!).
  - Arī automātiskie atpūtas izmēģinājumi ņem nejaušas pakotnes no visa atlikušā kataloga, tāpēc neviens sakopojums sākumā nevar aizkavēt atpūtas beigu pamanīšanu.
- **Tīrāks iestatījumu kopsavilkums failā `debug_log.py`:** precizēta `sessionid=` / `steamLoginSecure=` aizsegšanas izteiksme, tāpēc jau attīrīti vietturi kā `free_sessionid=<set len=24>` netiek pārrakstīti divreiz, bet katra īsta vērtība joprojām tiek aizsegta.

## [0.3.3] – 2026-12-14

### Pievienotas
- **Labā klikšķa izvēlne izlaišanai ar roku pie bezmaksas pakotnēm (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Labais klikšķis uz jebkuras rindas pie **🎁 Bezmaksas pakotnes** to uzreiz atlasa un atver tumšu izvēlni Steam stilā ar **⏭ Izlaist pakotni** (vai **↻ Atsaukt izlaišanu**, ja jau izlaista), **🌐 Atvērt Steam veikala lapu** un **📋 Kopēt AppID / SubID**.
  - **Darbojas tiešraidē arī aktīvas atpūtas laikā:** pavedieniem drošs pārklājums ar roku izlaistās uzreiz nodod darbojošajai bezmaksas pakotņu norisei / atpūtas izmēģinājumu ciklam, tāpēc iestrēgusi pakotne tiek izlaista jau nākamajā izmēģinājumā, neko neapturot un nerestartējot.
  - **Atsevišķa kategorija “👤 Izlaista ar roku” (`SKIP_CAT_MANUAL`):** glabājas failā `claimed_free.json`, galvenajā tabulā pareizi rādās kā *Izlaista ar roku* (arī pēc restartēšanas) un ar savu krāsu un filtru ir klikšķināmajā detaļu logā **`X skipped ↗`** (ar **↻ Mēģināt izvēlētās vēlreiz** vienā klikšķī).

## [0.3.2] – 2026-12-14

### Uzlabots
- **Vienmēr redzamas, lielākas, kontrastainas ritjoslas milzu katalogiem (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Roktura mazākais izmērs 10 % (`MIN_THUMB_FRACTION = 0.10`):** arī ar 25 000–100 000+ rindām pie **🎁 Bezmaksas pakotnes** velkamais ritjoslas rokturis paliek dāsni liels (ap 35–45 px augsts), nevis sarūk līdz 1–2 px šķembai, un visu sarakstu aptver lineāri no 1. rindas līdz pašai pēdējai.
  - **Pastāvīgs, platāks (~19 px), kontrastains izskats:** tēraudzils rokturis (`#5a84ab` ar 3 satveršanas līnijām, uzvirzot peli vai velkot kļūst gaišāks: `#7cc7f4` / `#66c0f4`) uz tumša `#12161d` ceļa – nekad nesaplūst ar paneli un nepaslēpjas.
  - **Izkārtojums, kas nekur netiek nogriezts:** vertikālās ritjoslas tiek liktas pirmās (`side="right"`) tabulā `VirtualTable`, iestatījumos, izlaisto logā un rindas logos, un žurnāla cilnes `ScrolledText` ritjosla, kas pati paslēpās, aizstāta ar to pašu pastāvīgo `ttk.Scrollbar`.

## [0.3.1] – 2026-12-14

### Pievienotas
- **Neaktivizējamas / reģionā bloķētas bezmaksas pakotnes pēc 3 apstiprinātiem noraidījumiem izlaiž automātiski (`src/steam_idle/freepackages.py`):**
  - Ja viena bezmaksas pakotne atsevišķi neizdodas ar Steam kļūdu (piem., `HTTP 500` reģiona ierobežojuma, vecuma ierobežojuma vai bojātas licences dēļ) **3 reizes** (maināms ar `Auto-skip after failures`, `0 = off` sadaļā **Iestatījumi → Bezmaksas pakotnes**), tā tiek automātiski izlaista un saglabāta failā `claimed_free.json`, tāpēc vairs neaizsprosto rindas sākumu.
  - **100 % droši pret atpūtu:** noraidījumi tiek skaitīti **tikai** tad, ja tajā pašā izpildē vēlāka aktivizēšana izdodas (`CLAIM_OK`) un pierāda, ka Steam nav 50/h atpūtā – derīgas pakotnes, kas īstas atpūtas laikā noraidītas kopā, nekad netiek nepamatoti izlaistas. Atkārtoti mēģinājumi tiek droši mīti ar strādājošām pakotnēm, un atpūtas izmēģinājumi paiet garām agrāk neizdevušajām, tāpēc neviena bojāta pakotne nevar aizkavēt atpūtas beigu pamanīšanu.
- **Klikšķināms detaļu logs “izlaistas ↗” zem “Pievienotas” (`src/steam_idle/app.py`):**
  - Klikšķis uz **`X skipped ↗`** tieši zem kartītes **Pievienotas** pie **🎁 Bezmaksas pakotnes** atver pārskatu ar meklēšanu un kategoriju filtru, kurā ir **katra** izlaistā pakotne ar AppID/SubID, kategoriju (**✖ Noraidīta (3×)**, **🔒 Vajag pamatspēli**, **– Nav bezmaksas SubID**, **● Jau ir**), precīzu iemeslu un laiku.
  - Ar **dubultklikšķi / `Enter`**, lai atvērtu pakotnes Steam veikala lapu, un pogām **↻ Mēģināt izvēlētās vēlreiz** un **↻ Mēģināt visas noraidītās vēlreiz**.

## [0.3.0] – 2026-12-14

### Pievienotas
- **Pielāgojama nepārtraukta atkļūdošanas žurnalēšana (`src/steam_idle/debug_log.py`):**
  - **Trīs žurnāla līmeņi**, izvēlami sadaļā **Iestatījumi → Papildinājumi** un tieši cilnes **📜 Žurnāls** rīkjoslā (stājas spēkā uzreiz un glabājas failā `config.json`):
    - **Izslēgts (`off`):** diskā neraksta vispār neko (žurnāla fails netiek izveidots).
    - **Tikai svarīgais (`important`, noklusējums):** pieraksta sesijas sākumu/beigas, iestatījumu/krātuves izmaiņas, bibliotēkas ielādes, sākšanas/apturēšanas/gaidstāves/kopsavilkumus, brīdinājumus, kļūdas un nenotvertus izņēmumus.
    - **Viss (`all`):** pilnas diagnostikas pēdas no katras apakšsistēmas (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` veikala HTTP/mēģinājumi/429/SubID/aktivizēšanas/atpūtas izmēģinājumi, `cleanup`, `crash`/`tk` izņēmumu āķi).
  - **Viens nepārtraukts fails ar tukšām rindām starp sesijām:** viss tiek pievienots failam `steam_idle.log` (restartējot nekad netiek pārrakstīts); katra palaišana ieliek **3 tukšas rindas** un skaidru sesijas virsrakstu (versija, PID, sistēma, Python, līmenis, datu mape).
  - **Automātiska noslēpumu aizsegšana:** Steam Web API atslēgas, `sessionid`, `steamLoginSecure` un Steam pilnvaras vienmēr tiek aizsegtas (`<REDACTED>`), pirms tās raksta diskā vai rāda saskarnē.
  - **Uzlabota cilnes 📜 Žurnāls rīkjosla:** līmeņa pārslēdzējs tiešraidē, izvēles rūtiņa **Šeit rādīt atkļūdošanas ziņas** (lai logā vērotu `[DEBUG/...]` pēdas), faila ceļš un lielums tiešraidē un pogas **📄 Atvērt žurnāla failu**, **📂 Atvērt mapi**, **🧹 Iztīrīt logu** un **🗑 Iztukšot failu**.

## [0.2.9] – 2026-12-14

### Labots
- **Mini pārlūka pierakstīšanās sīkfailu nolasīšana ar Microsoft Edge sistēmā Windows 11 (`src/steam_idle/steam_login.py`):**
  - Sistēmā Windows 11 Edge saderības slānis palaida bērnprocesu (`--edge-skip-compat-layer-relaunch`) un sākotnējo palaidēja PID pēc ~0,3 s beidza, tāpēc `capture_steam_login()` ziņoja “atcelts”, kaut gan pierakstīšanās logs palika atvērts, un pēc pierakstīšanās sīkfaili nekad netika nolasīti.
  - Tagad tiek nodoti `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` un `--no-service-autorun`, mini pārlūka darbība tiek vērota caur CDP (`/json/list` un WebSocket), nevis uzticoties palaidēja PID, nošķirtais logs tiek saudzīgi aizvērts ar CDP `Browser.close` (bez palikušiem procesiem, sīkfaili kārtīgi ierakstīti), pirms palaišanas tiek notīrīta novecojusi `steam_login_profile` bloķēšana, un pirms automātiskās aizvēršanas tiek atvērta parastā Steam veikala sākumlapa, nevis `/account/licenses/`.

## [0.2.8] – 2026-12-14

### Pievienotas
- **Iebūvēta Steam pierakstīšanās mini pārlūkā un automātiska sesijas atjaunošana ik pēc 24 h (`src/steam_idle/steam_login.py`):**
  - **Poga `🌐 Steam Login` vienam klikšķim** tieši pie **🎁 Bezmaksas pakotnes** un sadaļā **Iestatījumi → Bezmaksas pakotnes** – vairs nav ar roku jāmeklē `sessionid` un `steamLoginSecure` pārlūka izstrādātāja rīkos (F12)!
  - Atver tīru mini pārlūka logu (ar Windows jau esošo Microsoft Edge vai Chrome/Brave) tieši Valve oficiālajā lapā `store.steampowered.com/login/` ar nošķirtu profilu (`Documents\Steam Idle Automation\steam_login_profile`). Darbojas ar paroli, Steam Guard un Steam Mobile QR kodu; abus sīkfailus automātiski nolasa un pārbauda caur CDP tikai šajā datorā un mini pārlūku pats aizver.
  - **Automātiska sīkfailu atjaunošana pa nakti ik pēc 24 stundām:** ja mini pārlūkā vienreiz atzīmējat Steam rūtiņu *“Remember me”*, bezmaksas pakotņu norise beigušās 24 stundu `steamLoginSecure` pilnvaras automātiski un klusi atjauno fonā (`--headless=new`) un darbojas 24/7 bez pārtraukuma. Iestatījumos ir arī poga **✖ Dzēst pierakstīšanās profilu**, lai jebkurā laikā kārtīgi izrakstītos.

## [0.2.7] – 2026-12-14

### Pievienotas
- **Visas rindas izcēlums un dubultklikšķis uz Steam veikalu visās pārskata tabulās (`VirtualTable`):**
  - Klikšķis uz jebkuras rindas pie **🎁 Bezmaksas pakotnes**, **⏱ Spēles laiks** vai **🏆 Sasniegumi** izceļ visu rindu no kreisās līdz labajai (`#2e5c8a`), un atlase paliek pie tieši tās spēles arī ritinot vai pārkārtojot tiešraidē.
  - Dubultklikšķis uz rindas (vai `Enter`) atver spēles vai pakotnes Steam veikala lapu tieši jūsu pārlūkā (`store.steampowered.com/app/<appid>/` vai `/sub/<subid>/`).

### Labots
- **Fona procesa avārija `UnicodeEncodeError: 'charmap'` sapakotajā `.exe` (`entry.py` un `worker.py`):** `stdout`/`stderr` piespiedu kārtā lieto UTF-8 ar `errors="replace"`, funkcijai `say()` pievienots UTF-8 rezerves ceļš un aizsargāta `--worker` palaišana, tāpēc sasniegumu nosaukumi ar citu rakstību vai emocijzīmēm vairs neizraisa PyInstaller kļūdas logu.
- **Pilns 100 % bezmaksas pakotņu katalogs (`29,082 / 29,082`, nevis `20,704 / 29,082`):** visa kataloga šķirstīšana pēc atbilstības / visvairāk sasniegumiem pārslēgta uz Valve noteikto `Released_DESC` secību (pazūd ~15–35 % dublikātu starp lapām, ko radīja mainīgais Steam atbilstības rādītājs), un nepilnas vecās kešatmiņas tiek automātiski papildinātas, paturot visus saglabātos sasniegumu skaitus.
- **Steam sesijas beigas pa nakti vairs nebloķē, un `sessionid` atjaunojas automātiski:** pirms apstāšanās ar `CLAIM_AUTH_ERROR` `claim_free_license` tagad vēlreiz pārbauda `verify_session()`, lai atjaunotu nomainītus `sessionid` sīkfailus vai izslēgtu īslaicīgu kļūmi; ja sīkfaili pa nakti tiešām beidzas (Steam robeža ~24 h), bezmaksas pakotnes rāda brīdinājumu statusā, nevis sasaldē saskarni ar logu, un spēles laiks un sasniegumi darbojas tālāk.

## [0.2.6] – 2026-12-14

### Labots
- **Bezmaksas pakotņu skenēšana vairs neapstājas pēc dažiem tūkstošiem ierakstu (`src/steam_idle/freepackages.py`):**
  - **Pacietīga automātiska turpināšana pēc `HTTP 429` ar atpakaļskaitīšanu:** Valve veikala meklēšana ātrus pieprasījumus pēc ~20–30 lapām uz 1–3 minūtēm piebremzē (agrāk tas pārsniedza 30 s gaidīšanas robežu un skenēšanu pārtrauca). Skenēšana tagad kešatmiņu uzreiz saglabā, lapu tempu pielāgo (pamatā `0.4 s`, pēc 429 saudzīgi lēnāk), pati nogaida Valve ierobežojumu (`15 s → 30 s → 60 s …`) ar atpakaļskaitīšanu statusā un turpina, līdz ir 100 % (vai līdz pauzei ar roku).
  - **Atkopšanās no īslaicīgām tīkla kļūmēm, `IncompleteRead` un tukšām lapām kataloga vidū:** tagad tiek notverts `http.client.HTTPException` (piem., `IncompleteRead`), `5xx` / noilguma / aprauta JSON atbildes tiek automātiski mēģinātas vēlreiz, tukšas lapas kataloga vidū tiek mēģinātas vēlreiz, nevis skenēšana par agru atzīmēta kā pabeigta, un jebkurš negaidīts izņēmums tiek notverts saskarnes procesā, tāpēc skenēšana nekad nebeidzas klusi.

## [0.2.5] – 2026-12-14

### Pievienotas
- **Automātiska atsvaidzināšana sākot un darbības laikā + gaidstāve / vērošana jaunām spēlēm:**
  - **Sākot – svaiga bibliotēka:** klikšķis uz **▶ Sākt** pie **⏱ Spēles laiks** vai **🏆 Sasniegumi** tagad vienmēr vispirms ielādē jaunāko Steam bibliotēku (sasniegumiem arī pašreizējo progresu), tāpēc tikko pievienotas spēles tiek paņemtas uzreiz.
  - **Regulāra atsvaidzināšana tiešraidē (`auto_refresh_minutes`, noklusējums `3 min`, `0 = off`):** kamēr spēles laiks vai sasniegumi darbojas vai ir gaidstāvē, bibliotēka automātiski atsvaidzinās fonā (ar drošu starpību apvienošanu, tāpēc progress nekad neskaitās divreiz un nelec atpakaļ), un jaunatrastās spēles uzreiz nonāk darbojošos plānotāju rindās.
  - **Bezmaksas pakotnes pamodina uzreiz:** kad **🎁 Bezmaksas pakotnes** aktivizē jaunas spēles, atsvaidzināšana fonā automātiski pamodina **🏆 Sasniegumi** un **⏱ Spēles laiks**, tāpēc jaunās spēles tiek atbloķētas un idlotas bez pārtraukuma.
  - **Gaidstāves / pauzes režīms (`watch_for_new_games`, pēc noklusējuma ieslēgts):** kad spēles laiks vai sasniegumi pabeidz visas atvērtās spēles (vai sāk ar 0 atvērtām), tie paliek gatavībā kā **⏸ Gaidstāve** (dzintara zīmīte galvenē + atpakaļskaitīšana līdz nākamajai pārbaudei) un gaida jaunas spēles, līdz ar roku nospiežat **■ Apturēt**. **Pārlādēt** tagad darbojas arī izpildes un gaidstāves laikā.

## [0.2.4] – 2026-12-14

### Pievienotas
- **Virtualizētas pilna kataloga tabulas (`src/steam_idle/virtual_table.py`) – VISAS pakotnes ritināmas ar 60 kadriem sekundē:**
  - **🎁 Bezmaksas pakotnes:** pilnībā noņemta vecā 450 rindu robeža (`active`/`pending`/`done` ierobežojumi). Katra ielādētā un importētā pakotne (10 000–66 000+ ierakstu) tagad ir ritināmajā sarakstā – secībā aktīvās → visas atvērtās/gaidošās → visas pievienotās/izlaistās → visas jau piederošās – ar jaunu vietas kolonnu **`#`** un redzamā diapazona rādītāju (`Rows 1–18 of 66,122`).
  - **⏱ Spēles laiks un 🏆 Sasniegumi:** arī bibliotēkas pārskata tabula tagad lieto `VirtualTable`, tāpēc bibliotēkas ar 10 000+ nosaukumiem ritinās plūstoši.
  - **Ātra piederības pārbaude no kešatmiņas:** vietējās Steam `packageinfo.vdf` piederības pārbaudes tiek glabātas kešatmiņā (30 s, pārlādējot bibliotēku tiek atmestas), tāpēc 66 000+ pakotņu plūsma reāllaikā nekad neaptur saskarni.

## [0.2.3] – 2026-12-14

### Pievienotas
- **Pielāgojams atlikušais laiks visos 3 režīmos (`src/steam_idle/eta.py` + pastāvīgs `eta_stats.json`):**
  - **⏱ Spēles laiks:** rāda atlikušo ilgumu un gaidāmo beigu datumu/laiku (`Today HH:MM`, `Tomorrow HH:MM`, nedēļas diena vai datums) gan iepriekš, gan darbības laikā, ņemot vērā kopīgās 32 vietas un izmērīto procesa palaišanas laiku (vai `∞` bezgalīgajā režīmā).
  - **🏆 Sasniegumi:** lieto zināmo atvērto sasniegumu skaitu spēlē + iestatīto atstarpi + iemācīto Steam klienta laiku katrai spēlei, rāda aplēsto ilgumu, beigu laiku, spēles stundā un precizitātes pakāpi (`rough` → `learning` → `precise`).
  - **🎁 Bezmaksas pakotnes:** atsevišķa kartīte ar **atlikušo laiku visām atvērtajām**, ar tūlītēju aptuvenu aplēsi sākumā, aizsardzību pret lēcieniem pirmajās 90 sekundēs 50/h logā un Empirical-Bayes pielāgošanos ritmam stundu un vairāku dienu izpildēs, kas glabājas `Documents\Steam Idle Automation\eta_stats.json` (pēc 2+ dienām atlikušais laiks atspoguļo jūsu īsto ilgtermiņa ritmu arī pēc restartēšanas), un **skenēšanas atlikušais laiks** tiešraidē, kamēr darbojas `⚡ Load ALL`.

## [0.2.2] – 2026-12-13

### Pievienotas
- **Kopīgas 32 Steam vietas (`SteamSlotPool`) un pilnīgi neatkarīga sākšana / apturēšana:**
  - **⏱ Spēles laiks**, **🏆 Sasniegumi** un **🎁 Bezmaksas pakotnes** tagad var sākt un apturēt pilnīgi neatkarīgi – viena apturēšana vairs neaptur pārējos, un spēles laiks un sasniegumi var darboties vienlaikus, dalot Valve stingro 32 procesu robežu bez AppID sadursmēm.
  - **32 vietu brīdinājums** tiešraidē gan iestatījumos, gan galvenes zīmītē, kad kopējais sadalījums sasniedz `32 / 32` (piem., `31 Playtime + 1 Achievements`): vēl viena īsta spēle, ko palaidīsiet programmā Steam, spēles laiku neskaitīs.
- **Neierobežotas stundas vienā piegājienā (`hours_per_game = 0`) un bezgalīgais režīms:**
  - Ja **ne vairāk stundu vienā piegājienā** ir `0`, piegājiena robežas nav, un spēkā ir tikai **mērķa spēles laiks** (katra spēle darbojas vienā gājienā līdz mērķim + 6 min).
  - Ja gan **ne vairāk stundu vienā piegājienā**, gan **mērķa spēles laiks** ir `0`, idlo bezgalīgi (`∞`) līdz apturēšanai, ar skaidru brīdinājumu iestatījumos, ka spēles automātiski nemainīsies.
- **VISU bezmaksas pakotņu ielāde reāllaikā + pastāvīga diska kešatmiņa (`Documents\Steam Idle Automation\free_cache.json`):**
  - Plūsmā ielādē **visas** atbilstošās bezmaksas pakotnes (bez 250 ierakstu robežas!) lapās pa 100 ierakstiem, sasniegumu skaitus paņem tiešraidē, tabulu uzreiz pārkārto dilstoši, kad ierodas nosaukumi ar vairāk sasniegumiem, pēc restartēšanas vai filtra maiņas uzreiz ielādē no kešatmiņas un ļauj pauzēt/turpināt (`⚡ Load ALL` / `🔄 Rescan`).
  - Aktivizēšana tagad notiek nepārtraukti (`free_batch_size = 0` pēc noklusējuma) tieši no kataloga, kas kārtojas tiešraidē, kamēr plūst jaunas lapas, un `Batch x/50` vietā ir kopēja progresa josla pār visām atbilstošajām pakotnēm.

### Mainīts
- **Noņemta vecā sasniegumu atbloķēšanas rūtiņa sadaļā Iestatījumi → Papildinājumi:** spēles laika idlošana un sasniegumu atbloķēšana tagad ir 100 % nošķirtas savos pārskata apakšskatos.

## [0.2.1] – 2026-12-13

### Pievienotas
- **Automātisks atpūtas izmēģinājums (`free_cooldown_probe_enabled`, pēc noklusējuma ik pēc 60 s):**
  - Maināms sadaļā **Iestatījumi → 🎁 Bezmaksas pakotnes – automātiskā norise un atpūta**: Valve slīdošās 50/stundā atpūtas laikā ik pēc N sekundēm (noklusējums 60 s) izmēģina pirmo noraidīto pakotni. Ja vietas atbrīvojas agrāk (piem., ja pakotnes iepriekš pievienotas pārlūkā vai SteamDB), aktivizēšana turpinās uzreiz, nevis gaida pilnas 61 minūti.
- **Pēc atpūtas bez zudumiem no sākuma (`probe_cooldown_ready` un `rejected_items`):**
  - Katra pakotne, kas noraidīta atpūtas laikā vai tieši pirms tās (skaidrs ierobežojums vai HTTP 500 pēc kārtas), tiek paturēta un pēc atpūtas mēģināta vēlreiz no 0. vietas dilstošā sasniegumu secībā – neviena spēle nepaliek aizmirsta.

### Mainīts
- **🎁 Bezmaksas pakotnes pārskatā kā 3. apakšskats (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Tīrāka galvenā navigācija (`Overview`, `Settings`, `Log`) un glīts, kompakts bezmaksas pakotņu pārskats ar meklēšanu un filtriem, kas atstāj pēc iespējas vairāk vietas dzīvajai 6 kolonnu tabulai.
- **Tīmekļa sesijas un automātiskās norises iestatījumi pārvākti uz iestatījumiem:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, sīkfailu glabāšana, porcijas/atpūtas/atstarpes robežas, automātiskā izmēģinājuma intervāls un norises posmi tagad kārtīgi atrodas sadaļā **Iestatījumi**, ar vienu klikšķi sasniedzami caur **⚙ sesiju un norisi**.

## [0.2.0] – 2026-12-13

### Pievienotas
- **Sīks pārskats tiešraidē cilnē 🎁 Bezmaksas pakotnes:**
  - Pilna 6 kolonnu krāsaina pārskata tabula (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`), kas atjaunojas uz vietas (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`), ar porcijas progresa joslu un labi redzamu atpūtas atpakaļskaitīšanu.
- **🏆 Kārtošana “vispirms ar visvairāk sasniegumiem” (`achievements_desc`, noklusējums sasniegumu izvēlēm):**
  - Precīzu sasniegumu kopskaitu nepiederošām bezmaksas pakotnēm iegūst ~2 s (`IPlayerService/GetTopAchievementsForGames/v1` porcijās pa 100 ar API atslēgu vai līdztekus publisko `GetGlobalAchievementPercentagesForApp/v2` bez atslēgas) un kandidātus sakārto stingri dilstoši, tāpēc spēles ar visvairāk sasniegumiem tiek aktivizētas pirmās.
- **Poga ✔ Pārbaudīt sesiju un automātiska pārbaude startā (`verify_session`):** pārbauda jūsu `sessionid` + `steamLoginSecure` sīkfailus lapā `store.steampowered.com/account/licenses/`, rāda pierakstītā konta vārdu un automātiski atjauno `g_sessionID`.

### Labots
- **Sesija ar CookieJar (novērš 302 pārvirzīšanas cilpu, kuras dēļ tika izlaistas visas veikala lapas):** `SteamWebSession` tagad lieto īstu `http.cookiejar.CookieJar`, tāpēc Steam `Set-Cookie` pārvirzīšanas izdodas tīri un katra free-to-play veikala lapa pierakstītam lietotājam atrod savu precīzo `AddFreeLicense(subid)`.
- **Precīza Steam 50/stundā atpūtas noteikšana:** par atpūtu atzīst HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, angļu un vācu ierobežojuma ziņojumus un 3 noraidījumus pēc kārtas (piem., HTTP 500) – un ierobežotus vai kļūdainus ierakstus nekad uz visiem laikiem neaprok failā `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Pievienotas
- **Cilne 🎁 Bezmaksas pakotnes un automātiskā norise (nepārtraukti darbojas fonā – nekad nepauzē kā pārlūka cilne):**
  - **Sīka Steam veikala bezmaksas pakotņu meklēšana un filtri:**
    - Gatavas izvēles vienam klikšķim: **📦 VISAS pakotnes** (~66k+), **🎮 visas bez demoversijām** (~29k+), **🏆 bez demoversijām + sasniegumi** (~10k+) un **🎯 spēles + sasniegumi** (~7.6k+).
    - Sīkas veidu rūtiņas (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), funkciju filtri (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), meklēšana pēc atslēgvārda, kārtošana (`Relevance`, `Newest first`, `Best rated`) un priekšskatījuma tabula tiešraidē.
  - **SteamDB / SubID imports:** ielīmējiet SubID vai skriptu no `https://steamdb.info/freepackages/` – SubID tiek kārtīgi izvilkti, un jau piederošās pakotnes uzreiz izlaistas pēc `appcache/packageinfo.vdf` (<10 ms).
  - **`AddFreeLicense` aktivizēšana, kas ņem vērā ierobežojumu:** ievēro Valve 50 bezmaksas pakotņu stundā robežu, ar maināmu porcijas lielumu (noklusējums 45), atpūtu (noklusējums 61 min), pieprasījumu atstarpi, HTTP 429 apstrādi un saglabāšanu failā `claimed_free.json`.
  - **Automātiskā norise no sākuma līdz galam:** bez pārtraukuma saslēdz **1. pievienot bezmaksas pakotnes → 2. pārlādēt bibliotēku → 3. atbloķēt sasniegumus → 4. idlot spēles laiku**, pēc izvēles ar **nepārtrauktu ciklu**, kas fonā nogaida stundas atpūtu un automātiski paņem nākamo porciju.
  - **Steam tīmekļa sesija ar privātumu pirmajā vietā:** `sessionid` un `steamLoginSecure` pēc noklusējuma paliek tikai operatīvajā atmiņā (nekad netiek žurnalēti, nekad netiek rakstīti failā `config.json`, ja vien lietotājs sīkfailu saglabāšanu skaidri neieslēdz).

## [0.1.8] – 2026-12-13

### Pievienotas
- **Automātiska Steam atlieku tīrīšana (`cleanup_steam_leftovers`, pēc noklusējuma ieslēgta):**
  - Kad fona process pabeidz **neinstalētu** spēli (nevienā Steam bibliotēkā nav `appmanifest_<appid>.acf`), programma automātiski iztīra tukšo mapi `steamapps/shadercache/<appid>` (0 failu) un Steam izveidoto, bāreņos palikušo reģistra atslēgu `HKCU\Software\Valve\Steam\Apps\<appid>` – tiešām instalētas spēles un netukšas kešatmiņas nekad netiek aiztiktas.
- **Steam apkopes pogas ar vienu klikšķi iestatījumos:**
  - **🧹 Iztīrīt Steam atliekas tagad** iztīra visas agrāk sakrājušās tukšās ēnotāju kešatmiņas mapes un bāreņos palikušās reģistra atslēgas visās Steam bibliotēkās.
  - **🔄 Restartēt Steam** saudzīgi restartē Steam klientu (`steam.exe -shutdown` → palaišana bez izrakstīšanās), lai uzreiz notīrītu Steam atmiņā palikušo “instalēts” rādījumu.
- Skaidra norāde (pārskatā, iestatījumos un žurnālā pēc izpildes), ka neinstalētas spēles, kas programmā Steam īslaicīgi rādās kā “instalētas”, diskā aizņem 0 baitu un pēc Steam restartēšanas uzreiz atiestatās.

### Mainīts
- Fona procesi vairs neiestata `SteamOverlayGameId`, tāpēc Steam pārklājums vairs lieki neķeras klāt fona procesam bez loga.

## [0.1.7] – 2026-12-13

### Pievienotas
- **API atslēga un SteamID64 pēc izvēles (darbojas uzreiz bez iestatīšanas):**
  - Ja Steam Web API atslēga nav ievadīta, programma aktīvo Steam kontu automātiski nosaka no `config/loginusers.vdf` (ar `userdata/` kā rezervi), visu bibliotēku ielādē tieši no vietējās Steam klienta kešatmiņas un sasniegumu skaitus no `appcache/stats/*.bin` nolasa ar ātru parsētāju (<1 s simtiem spēļu).
  - Ja API atslēga ir iestatīta, tā paliek aktīva **hibrīda režīmā** (Steam Web API + vietējā kešatmiņa), ar pilnu spēles laiku no visām ierīcēm un 100 % pilniem sasniegumu skaitiem jau iepriekš.
- Rādītājs **Aktīvais režīms** tiešraidē un salīdzinājuma logs **ℹ️ Plusi un mīnusi** sadaļā **Iestatījumi → Steam konts (pēc izvēles)**, kā arī sīka salīdzinājuma tabula failā `README.md`.

### Mainīts
- Pirmā palaišana bez API atslēgas vairs nespiež atvērt iestatījumu cilni – bibliotēka uzreiz ielādējas no vietējā Steam klienta.

## [0.1.6] – 2026-12-13

### Pievienotas
- Atsevišķs iestatījums **Spēles reizē (1–32)** sasniegumu režīmam (`achievements_max_parallel`, noklusējums: **1**), pilnīgi neatkarīgs no spēles laika idlošanas vienlaicīgo spēļu robežas.
- Tempa priekšskatījums tiešraidē, apstiprinājuma logs un kartīte **Pašlaik darbojas** (`0 / 1` sasniegumu skatā, `0 / 30` spēles laika skatā) tagad rāda sasniegumu režīma paša robežu.

## [0.1.5] – 2026-12-13

### Labots
- Klikšķis uz **Sākt** pārskatā **🏆 Sasniegumi** tagad sāk tieši sasniegumu režīmu (nevis pārslēdzas atpakaļ uz spēles laiku), un pogas uzraksts pielāgojas automātiski (**▶ Sākt (Spēles laiks)** / **▶ Sākt (Sasniegumi)**).
- Sadaļā **Iestatījumi → Sasniegumu temps** pievienots priekšskatījums vienkāršā tekstā, tāpēc atšķirība starp `Max. per game (0 = all)` un `Delay (sec.)` ir skaidra uzreiz.
- Spēles laika idlošana ar ieslēgtiem sasniegumiem tagad nevaicā statistiku spēlēm bez atvērtiem sasniegumiem, un servera aizsargāti sasniegumi vairs netur spēles mūžīgi nepabeigtas.

## [0.1.4] – 2026-12-13

### Pievienotas
- Pilns **sasniegumu pārskats** blakus spēles laika pārskatam, pārslēdzams tieši pārskata cilnē (**⏱ Spēles laiks** | **🏆 Sasniegumi**):
  - Rāda katru jūsu bibliotēkas nosaukumu – vispirms darbojošās spēles, tad spēles ar atvērtiem sasniegumiem (vispirms tuvāk 100 %), pabeigtās (100 %), spēles bez sasniegumiem, izslēgtās un filtrētās – ar `unlocked / total`, progresa joslu katrai spēlei un statusu.
  - Kopējā sasniegumu progresa josla pār visām ieskaitītajām spēlēm ar sasniegumiem, ar pabeigto spēļu skaitu un kopējiem `unlocked / total` sasniegumiem.
  - Automātiska sasniegumu skaitu ielāde fonā visai bibliotēkai ar Steam grupveida API (`IPlayerService/GetTopAchievementsForGames/v1/`), un tabula un progress atjaunojas tiešraidē ar katru atbloķētu sasniegumu.
- **Rādīt sarakstu** tagad pielāgojas aktīvajam pārskata režīmam (rāda spēles laika rindu vai spēles ar atvērtiem sasniegumiem un to atlikumu).

### Mainīts
- **🏆 Tikai sasniegumi** spēles, kas jau ir pie 100 % sasniegumu (un spēles ar 0 sasniegumiem), automātiski izlaiž bez liekiem procesiem, priekšroku dod spēlēm tuvāk 100 % un pārslēdz pārskatu uz **🏆 Sasniegumi**.

## [0.1.3] – 2026-12-13

### Pievienotas
- Sasniegumu tempa iestatījumi (gan **tikai sasniegumiem**, gan spēles laika idlošanai):
  - **Ne vairāk par spēli** (`--achievements-max`, `0 = all`): ierobežo, cik sasniegumu vienā izpildē tiek atbloķēts katrā spēlē. Spēles ar vēl bloķētiem sasniegumiem failā `achievements_done.json` netiek atzīmētas kā pabeigtas, tāpēc nākamā izpilde kārtīgi turpina.
  - **Atstarpe (sek.)** (`--achievements-delay`, `0 = instant`): starp atbloķētajiem sasniegumiem gaida iestatīto sekunžu skaitu un pēc katra izsauc `StoreStats()`, tāpēc Steam pieraksta atšķirīgus laikus, bet apturēšana joprojām reaģē uzreiz.
- Iestatījumos izvēlama kopīga **Datu mape** (noklusējums: `Documents\Steam Idle Automation` – kopīga instalētajai, pārnēsājamajai `.exe` un pirmkoda versijai), pārslēdzama starp **Dokumenti (kopīgi)**, **Blakus programmai (pārnēsājama)**, **AppData** un **Cita mape…**, ar pogām **Pārlūkot…** un **Atvērt**. Esošie faili `config.json` / `done.json` / `achievements_done.json` pirmajā startā tiek automātiski importēti, oriģinālus nedzēšot.

### Mainīts
- Iestatījumu cilni tagad var ritināt, tāpēc pogas “Saglabāt” un “Atiestatīt” ir sasniedzamas arī mazākos ekrānos vai ar lielu Windows DPI mērogu.

## [0.1.2] – 2026-12-13

### Labots
- Sasniegumi tagad darbojas arī ar SDK 1.35–1.49 `steam_api64.dll` kopijām, kas neeksportē `SteamAPI_SteamUserStats_v011` vai `SteamUserStats()`: ietinējs `ISteamUserStats` iegūst caur `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` ar precīzu ABI versiju, kas noteikta pēc DLL eksportiem (tas novērš vtable neatbilstības).
- `load_stats()` tagad gaida, līdz no Steam tiešām saņemts lietotāja sasniegumu stāvoklis (ne tikai shēmas skaits), vajadzības gadījumā pēc atpakaļsaukumu apstrādes vienreiz atkārto `StoreStats()` un, meklējot DLL automātiski, izlaiž senus DLL pirms 1.24 bez vienkāršajiem sasniegumu eksportiem.

## [0.1.1] – 2026-12-13

### Labots
- Windows laidienu darbplūsma izpildāmo failu izmēģinājumu tagad veic ar `python packaging/build.py --smoke-test` (`subprocess.run`), nevis PowerShell, tāpēc pārnēsājamais `.exe` un instalētāja `.exe` droši nonāk GitHub laidienos.

## [0.1.0] – 2026-12-13

### Pievienotas
- Vietējās Steam klienta bibliotēkas lasītājs (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` un `userdata/<id>/config/localconfig.vdf`): atrod bezmaksas licences, maz vai nekad nespēlētas spēles un piederošas programmas/rīkus, ko Steam Web API izlaiž, kopā ar to īsto vietējo spēles laiku un sasniegumu pazīmēm.
- Lietošanai gatavi Windows izpildāmie faili – Python nav jāinstalē:
  - **Pārnēsājamā** (`SteamIdleAutomation-v0.1.0-portable.exe`): viens patstāvīgs `.exe`, kas iestatījumus, progresu un žurnālus glabā tieši sev blakus.
  - **Instalētājs** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno Setup instalētājs ar ierakstu izvēlnē “Sākt”, darbvirsmas īsceļu pēc izvēles, atinstalētāju un kārtīgu lietotāja datu glabāšanu mapē `%APPDATA%\Steam Idle Automation`.
- Automātiska `steam_api64.dll` atrašana jūsu instalētajās Steam spēlēs (priekšroka modernam 64 bitu DLL ar sasniegumu atbalstu; ar roku blakus programmai nolikts DLL joprojām ir pirmais).
- Programmas ikona (`assets/icon.ico`), vietējās būvēšanas skripts (`packaging/build.py`) un automātiska Windows laidienu būvēšana ar GitHub Actions.

### Mainīts
- Sapakotie izpildāmie faili fona procesus palaiž ar `--worker`, nevis `python -m steam_idle.worker`.
- Bibliotēkas kopsavilkums žurnālā tagad skaita visas vietēji atrastās programmas un rīkus, ne tikai instalētos.

## [0.0.9] – 2026-12-13

### Pievienotas
- Vairāk avotu: bezmaksas licences (`include_free_sub`), nosaukumi, ko Valve vēl nav pārbaudījis, katra programma/rīks/programmatūra, kas instalēta jebkurā Steam bibliotēkas mapē, un jūsu pašu AppID.
- Filtri pārskatā: spēles, bezmaksas, programmas un rīki, savi AppID, un meklēšana pēc nosaukuma. Idlo tikai nosaukumi, kas iziet cauri filtriem.
- Poga 🔄 Pārlādēt; bibliotēka ielādējas automātiski, kad logs atveras.

### Mainīts
- Pārskats vienmēr rāda visu bibliotēku: katram nosaukumam veidu, stundas (nospēlētās / mērķis), progresu procentos un statusu (darbojas, gaida, atvērta, pabeigta, izslēgta, izfiltrēta). Darbojošās ir pirmās.
- Kopējā progresa josla tagad aptver visu bibliotēku (izslēgtās un izfiltrētās neskaitās).

### Labots
- Kļūdas ziņojums, ielādējot bibliotēku, varēja logu nobrucināt, nevis parādīties.

## [0.0.8] – 2026-12-13

### Pievienotas
- Poga “🏆 Tikai sasniegumi”: atbloķē visus sasniegumus katrā spēlē, kurai tādi ir, neidlojot spēles laiku. Katra spēle ir atvērta tikai dažas sekundes, vienlaikus līdz iestatītajam skaitam. Izņēmumu saraksts joprojām ir spēkā; spēles bez sasniegumiem tiek izlaistas.
- Atsevišķs progresa fails `achievements_done.json`; pabeigto saraksts rāda katrā spēlē atbloķētos sasniegumus, un žurnāls rāda izpildes kopskaitu.
- Fona procesa opcija `--achievements-only`.

## [0.0.7] – 2026-12-13

### Mainīts
- “Izlaist spēles virs” tagad ir **mērķa spēles laiks**: katra spēle darbojas tikai tik ilgi, līdz ir nedaudz pāri mērķim (+6 minūšu rezerve), piem., nospēlētas 12,5 h un mērķis 13 h → darbojas 0,6 h. “Stundas uz spēli” tagad ir augšējā robeža vienai izpildei.
- Rinda sākas ar mērķim tuvākajām spēlēm. Saraksta skats rāda, cik ilgi katra spēle darbosies, un atlikušā laika aplēse lieto katras spēles pašas laiku.
- Spēle, ko pārtrauc augšējā robeža, netiek atzīmēta kā pabeigta, tāpēc nākamā izpilde to turpina.

## [0.0.6] – 2026-12-13

### Pievienotas
- Pārskats tiešraidē: darbojošos spēļu tabula ar statusu, nostrādāto laiku, atlikušo laiku un progresa joslu; kartītes ar darbojošos, gaidošo, pabeigto skaitu un kopējo atlikušo laiku; kopējā progresa josla; saraksti “Nākamās” un “Pabeigtas šajā izpildē”.
- Mūsdienīgs tumšs dizains ar cilnēm (Pārskats, Iestatījumi, Žurnāls).

### Mainīts
- Iestatījumi ir sagrupēti un izskaidroti; testa AppID lauks ir skaidri apzīmēts kā vajadzīgs tikai testa pogai, un pārskats pasaka, ka “Sākt” visu bibliotēku ielādē automātiski.

## [0.0.5] – 2026-12-13

### Pievienotas
- Grafiskā saskarne (`start.bat`): lauki API atslēgai (paslēpta), SteamID64, stundām uz spēli, vienlaicīgajām spēlēm, spēles laika robežai, izņēmumu sarakstam, sasniegumiem un valodai; pogas testam, sarakstam, sākšanai, apturēšanai un pabeigto atiestatīšanai; žurnāls tiešraidē un statusa rinda.
- Bibliotēkas ielāde caur `IPlayerService/GetOwnedGames`, ieskaitot spēlētas free-to-play spēles, ar skaidriem ziņojumiem par nepareizu atslēgu vai privātu profilu.
- Rinda ar līdz 32 vienlaicīgām spēlēm, kas izlaiž pabeigtās, izslēgtās un ilgi spēlētās; progress saglabāts failā `done.json`, iestatījumi failā `config.json`.
- Aplēstais kopējais ilgums saraksta skatā.
- Kārtīga visu spēļu izbeigšana, apturot un aizverot logu.
- Žurnāla faili `steam_idle.log` (saskarne) un `test_worker.log` (testa skripts).

## [0.0.4] – 2026-12-13

### Pievienotas
- Fona process `steam_idle.worker`: ar `steam_api64.dll` (ctypes) piesakās Steam ar spēles AppID, darbojas noteiktu laiku un kārtīgi beidzas.
- Dažādu SDK versiju atbalsts (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 un vecais piekļuves veids; pēc izvēles `RequestCurrentStats`).
- Visu sasniegumu atbloķēšana pēc izvēles (`--achievements`, pēc noklusējuma izslēgta).
- Apturēšana ar apturēšanas failu, vecākprocesa uzraudzību vai Ctrl+C.
- `test_worker.bat`: tests ar dubultklikšķi ar AppID 480 (Spacewar) uz 2 minūtēm.
- Automātiski testi ar atdarinātām Steam bibliotēkām un testu darbplūsma.

## [0.0.3] – 2026-12-13

### Labots
- Laidienu darbplūsma kodu tagad paņem ar parastu git, jo `actions/checkout` neatbalsta SHA-256 repozitorijus.

## [0.0.2] – 2026-12-13

### Pievienotas
- Projekta pamats: README, MIT licence, `.gitignore`, izmaiņu žurnāls.
- Automātiska laidienu un pakotņu darbplūsma (GitHub Actions).
- Instalēšanas pamācība un ceļvedis.
- README un izmaiņu žurnāla tulkojumi 16 valodās (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Pievienotas
- Pirmais commit: repozitorijs ar savu README.
