# Muudatuste logi – Steam Idle Automation (arvutirakendus)

> 🌍 [English](../../CHANGELOG-Python.md) · Eesti

Versioon, mis siit puudub, ei sisalda selle programmi muudatusi.

## [4.1.4] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Lisatud – Demod jäävad välja ja neil on oma ruut
- **Rakendused, tööriistad ja demod eraldi:** igaühel on nüüd oma ruut kõikjal, kus neid seni koos valiti. Demod on algul väljas ja kui miski need sisse lülitab, ilmub väike märkus.
- **Päris kontroll:** mis on demo, ütlevad Steami enda andmed, mitte nimi. Kuni demod on väljas, ei saa ükski neist mänguaega, ükskõik kuidas see käivitataks. Ootavad ka nimed, mida Steam ei tuvasta, ja te näete, kui palju neid on.
- **Tasuta paketid:** iga paketti kontrollitakse enne lisamist demode suhtes.
- **Testid:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Parandatud – Programm ei hangu enam
- **Seisakuid enam pole:** alates v4.0.0 võisid elav sõlm ja mängupiltide laadimine teineteist igavesti oodata. Aken hangus, protsessor töötas ligi 100 % peal ja telefonirakendus teatas, et arvuti on võrgust väljas. Nüüd ei oota kumbki teist.
- **Lülitasite sõlme seepärast välja?** Võite selle uuesti sisse lülitada.
- **Testid:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Lisatud – Osta puuduvad kaardid: täitke alustatud komplektid ja vaadake, mida see teie Steami tasemele annab
- **Lõpetage, mida alustasite:** loend näitab nüüd ainult seda, mis iga komplekti järgmisest märgist veel puudu on, nii et 22 kaardist komplekti kohta saab peotäis. Arvestus kuni valitud märgi tasemeni on ühe puudutuse kaugusel.
- **Järjestage omamoodi:** vähim puuduvaid kaarte, odavaim, enim mängitud või nime järgi, nüüd ka telefonis.
- **Mida see annab:** leht ütleb, mitu märki ja umbes kui palju raha järgmine Steami tase nõuab ning mitu XP-d annavad kõik pooleli komplektid kokku. Täis komplektid ja kaardid, mis veel tasuta langevad, loetakse eraldi.
- **Testid:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Lisatud – Elav sõlm ülevaates
- **Üks pilk ütleb, mis käib:** iga käiv mäng on valguspunkt, mis rändab mööda terastraate, oranž tundide ja sinine saavutuste jaoks. Roheline punkt on teel, kui lisatakse tasuta pakette. Kuni midagi käib, õõtsub ruumis ka sõlm ise; kui midagi ei käi, seisab see paigal nagu külm teras ega kuluta arvutusvõimsust.
- **Uudised valgusena:** iga uus saavutus saadab sinise valgusrõnga üks kord läbi kogu sõlme, iga uus tasuta pakett rohelise.
- **Teie valik:** sätete jaotises „Kujundus“ saab sõlme panna liikuma, paigal seisma või välja lülitada. Väikeses aknas kolib see paanile „Mis käib“, nii et loend ei kaota ühtki rida.
- **Testid:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Parandatud – Osta puuduvad kaardid: arvuti loeb iga komplekti hinnad
- **Kõik, mitte ainult esimesed kümme:** arvuti loeb nüüd kõigi sobivate komplektide hinnad vähehaaval, olenemata sellest, kas telefon on avatud. See küsib Steami jaoks piisavalt aeglaselt, nii et pikk loend võtab mõne tunni, ja pärast taaskäivitamist jätkab see sealt, kus pooleli jäi.
- **Vana hind jääb nähtavale, koos kuupäevaga:** varem kadus see kuue tunni pärast ja tuli tagasi kui „hind teadmata“. Ostukorvi ei täideta endiselt kunagi vanade hindadega; arvuti küsib enne Steamilt uuesti.
- **Näete, kui kaugel see on:** arvuti ja telefon näitavad näiteks „120 / 507“ ja ütlevad, miks mõni hind veel puudub.
- **Testid:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Parandatud – Aken jääb käeulatusse, kui monitore välja ja sisse lülitatakse
- **Tagasi oma kohal:** kui monitore välja või sisse lülitatakse, loobib Windows akent ringi. Umbes kolm sekundit pärast seda, kui asjad rahunevad, paneb programm selle tagasi sinna, kus see oli, samale monitorile.
- **Tiitliriba jääb ekraanile:** mõni leht tegi akna monitorist kõrgemaks ja see kasvas ülespoole, kuni tiitliribani enam keegi ei ulatunud. Nüüd ei saa ükski leht seda teha.
- **All hoitud F11 loeb ühe korra:** varem vahetas see täisekraani ja akna vahel kuni 31 korda sekundis ja tegumiriba vilkus kaasa.
- **Testid:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Lisatud – Kaksteist pisiasja vanast aknast on tagasi
- **Küsib enne, kui valus on:** „Tühjenda sisselogimisprofiil“ küsib nüüd enne. Ja kui kustutate Steami kataloogi, ütleb küsimus juba ette, et selle uuesti laadimine võtab umbes pool tundi.
- **Annab endast märku:** kui sätteid ei saa salvestada, jääb teade alles, kuni see õnnestub, ja programm proovib iga minut uuesti. Logi ütleb nüüd, millal käitus ooterežiimi läheb ja miks käivitamine veel hindu või läbimisaegu ootab.
- **Tasuta paketid:** lülitage liikide juures välja „Kasuta Steami poeotsingut“ ja läbi töötatakse ainult teie kleebitud SteamDB loend. Loendi all näete, millised read on ekraanil.
- **Selgitused ja üks klahv:** vihjed on tagasi käivitusnuppudel, varukoopiate juures, poeotsingus ja kella kõrval oleva ikooni kohal. Klahv Delete võtab mängu esitusloendist välja ja logi märgib jälle rohkem muudatusi üles.
- **Testid:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Lisatud – Teie määrate, mitu juhuslikku paketti pärast keeldumist kontrollitakse
- **Juhuslikud paketid, mida kontrollida pärast keeldumist:** pärast keeldumist otsustab 1, 2, 3, 5 või 10 juhuslikku paketti või nii mitu, kui vaja, kuni üks õnnestub. Alguses on see 2. Selle leiate jaotisest Sätted › Tasuta paketid.
- **Üks lüliti kolme asemel:** „Kuni üks õnnestub“ proovib edasi ka pausi ajal, järjest pikemate vahedega 1 kuni 10 minutit ja alati teise paketiga. See asendab vana testi puhkeajal, selle intervalli ja automaatse vahelejätmise pärast ebaõnnestumisi.
- **Testid:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Parandatud – Üks tagasi lükatud pakett ei pea enam kinni kõiki teisi tasuta pakette
- **Järjekord liigub jälle:** kui Steam paketist keeldus, küsis programm põhjust teist korda, sattus sisselogimislehele ja pidas seda Steami aktiveerimiste piiranguks. Nüüd loeb Steami esimene vastus. Pärast keeldumist otsustavad kaks juhuslikku paketti: kui üks läheb läbi, langeb välja ainult tagasi lükatud pakett; kui mitte, teeb programm pausi. Iga kontroll loosib uued.
- **Steami enda sõnad on tagasi:** pakett näitab, mida Steam tegelikult ütles. Kui põhitoode puudub, läheb pakett kohe jaotisse „Vahele jäetud“, ilma pausita.
- **Testid:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Parandatud – Täisekraanist on nähtav väljapääs ja teine käivitamine ei ava teist programmi
- **Käepidemega uks:** pärast F11 vajutamist lülitas maksimeerimisnupp ainult täisekraani ja maksimeeritud akna vahel. Nüüd on tiitliribal „Välju täisekraanist“. Välja viivad ka Esc, topeltklõps, maksimeerimisnupp ja tiitliriba tõmbamine, tagasi endise suuruse juurde.
- **Ühest piisab:** kui programm juba käib, toob järgmine käivitamine selle akna ette, mitte ei ava teist programmi, mis käivitaks samad mängud veel korra. Kui see on parajasti sulgumas, siis uus ootab. Logi ütleb nüüd, kes selle käivitas ja kuidas aken muutub.
- **Enam ei kahane:** maksimeerituna suletud aken kaotas iga käivitamisega umbes 16 pikslit. Nüüd hoiab see oma suurust.
- **Testid:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Muudetud – Iga loend täidab akna, mis suuruses see ka poleks
- **Enam pole tühja maad:** iga suur loend ulatub nüüd alumise servani, mänguajas, saavutustes, tasuta pakettides ja kõigil teistel lehtedel, igas akna suuruses. Seni määras kõige täidetum leht teiste kõrguse ja nende all laius söötis maa.
- **Suum jääb sisse:** suurem või väiksem muudab ainult ridu, teksti ja pilte. Loendi raam ei liigu. Ridu ei lõigata endiselt kunagi pooleks.
- **Kolm valikut vähem:** sama kõrgus, millised loendid seda jagavad ja kindel ridade arv on kadunud. Vanad väärtused teie sätetes ei tee enam midagi.
- **Testid:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Parandatud – Vaiksed värskendused hoiavad töölaua otsetee alles, ebaõnnestunud Setup ütleb seda
- **Teie töölaud jääb selliseks, nagu see on:** kui Windowsi Setup käib aknata, näiteks skriptist või paketihaldurist, ei kustuta värskendus enam töölaua otseteed. Ka see, mille te ise kustutasite, ei tule tagasi. Programmi enda seest tehtud värskendustel seda viga kunagi polnud.
- **Ebaõnnestumist nimetatakse ebaõnnestumiseks:** kui installimine ei õnnestu, lõpetab aknata Windowsi Setup nüüd veakoodiga, mitte ei teata edust. Linuxi Setupi aken teeb sama.

- **Testid:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Lisatud – Fontide täring: teine font iga paari minuti, tunni, päeva, nädala või kuu tagant
- **Üllatus graafiku järgi:** valikuga „Vaheta fonti juhuslikult“ jaotises „Fondid“ loosib aken uue fondi iga 20 minuti, iga 3 päeva järel või kord kuus, nagu soovite. See on väljas, kuni te selle sisse lülitate.
- **Teie reeglid:** valige, millised fondid osalevad (kaasasolevad, lemmikud, selle arvuti omad või kõik), millised liigid ja kas muutub kõik, ainult pealkirjad või iga osa eraldi. Ükski font ei tule teist korda enne, kui kõik on ära olnud.
- **Alati on tagasitee:** „Too minu font tagasi“ teates, salve menüüs või Ctrl+Shift+F toob teie enda fondi kohe tagasi. Need nupud on alati kirjutatud tavalise fondiga, isegi kui täring valis hieroglüüfid.
- **See ei jää jalgu:** osalevad ainult fondid, mis oskavad teie keelt kirjutada, internetist ei laadita midagi ja vahetus ootab, kuni te tipite, kerite või vastate küsimusele. Idlemine ei märka sellest midagi.
- **Proovige fonte oma tekstiga:** jaotises „Fondid“ saab teie proovitekst olla näha loendi igal real („Ka loendis“), koos valmis näidistega tähtede ja sarnaste märkide jaoks nagu 0 ja O. Märkige parimad tärniga.
- **Omad lehed:** sätete lõpus on nüüd „Fondid“ ja selle all „Keeled“. Keeli tuuakse ja eemaldatakse otse seal, teise aknata, ja murded saavad oma loendi.

- **Testid:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Lisatud – Keeled ja fondid elavad ainult oma kaustades
- **Pange sisse ja see ongi olemas:** pange keelefail kausta `languages` või font kausta `fonts` ja pärast järgmist käivitamist saate selle valida. Kustutage see ja see on läinud. Midagi muud pole vaja muuta.
- **Puudumine pole draama:** mis on katki või puudu, jäetakse sõnatult vahele, ainult logi teeb märkme. Kui valitud keel puudub, räägib programm inglise keelt, muidu mis tahes keelt, mille see leiab; kui font puudub, võtab see standardse. See käivitub isegi siis, kui mõlemad kaustad on tühjad.
- **Iga fail räägib enda eest:** keelefail ütleb ise oma nime, kirjasuuna ja arvuvormingu. Keskset loendit enam pole, nii et üks fail ei saa teistele jalga ette panna.
- **Teie enda failid jäävad:** Setup, värskendused ja allalaadimine jätavad need rahule. Kui muutsite programmi keelefaili, pannakse teie versioon andmekausta hoiule, enne kui värskendus selle asendab.
- **Otse kausta:** aknas „Halda keeli“ on uus nupp „Ava kaust“. Keeled on nüüd tähestiku järjekorras, inglise keel esimesena.

- **Testid:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Lisatud – Brauserilaiendus: turuväärtused Steami lehtedel
- **Mis asjad väärt on:** turu otsingus ja teie inventaris näitab väike märgis igal esemel, mida te selle eest pärast tasusid saaksite ja mitu teil neid on. Väärtused tulevad sellest, mida programm juba teab, nii et terve leht ei maksa Steamile ühtegi küsimust. „≈“ tähistab ligikaudset väärtust kogu turu loendist.
- **Ese, mille leht on lahti:** hind, mida te pärast tasusid saate, mitu teil neid on, muutus 30 päeva ja aasta jooksul, viimase aasta hinnavahemik ja viimase 24 tunni müügid.
- **Teie inventar:** inventari leht näitab, mitu eset teil on ja mida need pärast tasusid sisse toovad.
- **Märgid:** märgi lehel toob üks klõps selle, mida puuduvad kaardid järgmise taseme ja kõrgeima taseme jaoks maksavad. Järgmine nupp avab nende kaartidega Steami enda ostulehe.
- **Ainult vaatab:** laiendus ei osta, müü ega kinnita kunagi midagi, seda teete teie Steamis. Iga osa saab välja lülitada ja te valite, millist summat märgised näitavad ja millisest summast alates need ilmuvad.

- **Testid:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Parandatud – Keeled jäävad, lahti ühendatud modid ei lähe kaduma, programmid käivituvad kindlalt
- **Katkine keelefail astub kõrvale:** programm võtab siis järgmise korras faili, mitte ei näita lünki. Üks ebaõnnestunud allalaadimine ei hoia enam teisi kinni, viga teatatakse üks kord, mitte ikka ja jälle, ning ekraanil oleva keele eemaldamine ei aja akent enam krahhi.
- **„Programmid teie mängude juurde“ ei jää kinni:** üks programm, mis ei käivitu, ei peata enam teisi, ja see, mis on parajasti sulgumas, käivitub järgmise mängu jaoks uuesti. Tühjendatud ajalugu jääb tühjaks. Linuxis käivituvad ka otseteed ja lihtsad skriptid.
- **Lahti ühendatud ketas pole kadumine:** „Töökoja modid“ ei teata enam, et teie modid on kadunud, ainult sellepärast, et ketas puudub. Üks mod, mis ei mahu või mida ei saa lugeda, ei lõpeta enam ülejäänute kopeerimist.
- **„Fondid“ ei unusta midagi:** fondid, mille nimes on ülakoma, töötavad, lahti ühendatud kettal olev font jääb valituks ja täis ketas ei maksa teile enam laaditud fontide loendit.
- **Kasutuses olev fail on ainult kasutuses:** kui „Häbihunnik“, „Mängupäevik“, „Steami allalaadimised“ või mängimise ajalugu ei saa oma faili hetkeks lugeda, ei pane nad enam selle asemele vanemat varukoopiat. Windowsis ootab aken harvemini, kui midagi salvestatakse.

- **Testid:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Lisatud – Valige oma font: 60 kaasas, üle 1800 veel vajadusel
- **Igale osale oma font:** jaotises „Välimus“ → „Fondid“ valite, millega on kirjutatud tekst, pealkirjad, loendid ja kood. Aken muutub kohe ja üks klõps toob tavalise fondi tagasi.
- **Loend, mis tuleb toime tuhandetega:** iga nimi on kirjutatud oma fondiga, isegi enne, kui te selle laadite. Otsige ja filtreerige liigi, päritolu ja kirja järgi ning proovige oma lauset igas suuruses.
- **Laadige ainult seda, mis meeldib:** 60 fondiperet tulevad programmiga kaasa. Üle 1800 tasuta fondi Google Fontsist saab nupuga „Laadi“ ühekaupa laadida, alati kontrollitult ja koos litsentsiga.
- **Teie enda kogu:** valikuga „Oma kaustad“ näitate programmile oma fondikaustu. Neid ainult loetakse, midagi neis ei muudeta ega kopeerita.
- **Tühje kaste pole:** mida font kirjutada ei oska, näiteks araabia, hindi või jaapani keelt, kirjutab sobiv teine. 19 kirja jaoks tulevad kaasa väikesed Noto fondid juhuks, kui teie süsteemis neid pole.

- **Testid:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Parandatud – Märkmeid ei kirjutata kunagi üle ja ükski käivitusprogramm ei kaota oma mänge
- **Keegi ei kirjuta teie märget üle:** enne kui „Mängumärkmed“ salvestab, vaatab see, mis failis nüüd on. Kui teine arvuti või teie telefon on märget vahepeal muutnud, ütleb programm seda ja teie tekst jääb aknasse.
- **Suletud tähendab salvestatud:** märkme aken sulgub alles siis, kui märge on päriselt salvestatud. Hetkeks kasutuses olev fail või teine Steami konto ei maksa teile enam teksti ja see ei satu kunagi valele kontole.
- **Meeldetuletused loevad õigesti:** unerežiim ja muudetud kell ei riku enam mänguaega ning ümber kirjutatud märget näidatakse uuesti.
- **Üks katkine fail ei peata kedagi:** kui käivitusprogrammil on fail, mida ei saa lugeda, näitab „Teiste poodide mängud“ ikkagi kõike selle teistest failidest ja hoiab ülejäänu eelmisest korrast alles. Seni võisid puududa kõik selle käivitusprogrammi mängud.
- **Uudis on ainult see, mis on uus:** esimest korda loetav käivitusprogramm, teine võrdlusviis või teine arvuti sama kaustaga ei too enam teateid mängude kohta, mis teil on aastaid olnud.
- **Peidetud jääb peidetuks:** peidetud mäng ei ilmu enam lehele „Teiste poodide mängud“, kui see tuleb ainult pere teegist või teie teek alles laadib. Tunde näidatakse ühe kümnendkohaga, nii et pool tundi pole enam „0 h“.

- **Testid:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Parandatud – Steami pilv kopeeritakse päriselt ja mängijate arvud teavad, mis on tavaline
- **Koopiad tulevad tõesti ise:** kes avas iga paari päeva tagant lehe „Salvestused Steami pilves“, lükkas automaatset kopeerimist muudkui edasi. Ja pärast viga, peatamist või programmi lõppu jätkub see nüüd mõne tunni pärast või järgmisel käivitamisel, mitte alles päevi hiljem.
- **Üks katkine leht ei peata kedagi:** kui Steam ei oska ühe mängu faile näidata, kopeeritakse kõik teised ikkagi. Ja kui Steam oma lehe ümber ehitab, ei väida programm enam, et sellel on täielik koopia.
- **Kaks kontot, kaks kausta:** kui kahel kontol ühes arvutis on sama mäng, saab kumbki oma kausta. Seni võis üks teise salvestused vanemate versioonide seast välja tõrjuda.
- **Veidrad nimed, sügavad kaustad:** failid, mille aadressis on täpitähti või tühikuid, jõuavad kohale, samuti väga pikad teed Windowsis.
- **Lõputut ootamist pole:** võrguketas, mis kunagi ei vasta, ei hoia arvutit enam sees. Ja mäng, mille avate siis, kui Steamilt veel küsitakse, näitab nüüd tühja loendi asemel oma faile.
- **„Mängijate arvud“ õpib ka siis, kui vaatab harva:** iga viie päeva järel või harvem vaadates polnud tavaline arv kunagi teada. Vastuseta mängud ei hoia enam kõiki teisi kinni ja nullist ärkav mäng on kõige üleval.
- **Väljas tähendab väljas:** kui lülitate „Mängijate arvud“ vaatamise ajal välja, lõpeb see kohe. Suured teegid ei peata enam akent salvestamise ajal ja väljudes ei lähe midagi kaotsi.

- **Testid:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Parandatud – Käivitussuvandid jäävad terveks, paroolid jäävad peitu ja ükski DLC ei jää välja
- **Paroolid jäävad arvutisse:** „Käivitussuvandid“ peidab need nüüd telefoni eest ka siis, kui need on ülakomades, semikooloni järel või veebiaadressi sees.
- **Lisamine lisab ainult puuduva:** mall `-novid -nojoy` ei pane `-novid` enam kaks korda. Muutujad nagu `PROTON_LOG=1` jäävad kõige ette, muidu poleks mäng käivitunud.
- **Midagi ei kustutata kogemata:** kui muudate mitut eri käivitussuvanditega mängu ja vajutate tühja rea juures OK, jäävad kõik nii, nagu on. Millegi väljavõtmine ei puuduta enam mänge, millel seda kunagi polnud.
- **Kohe valmis:** käivitussuvandid avanevad ka enne teegi laadimist. Seda, mida muudate Steamis endas, märgatakse ka siis, kui teine muudatus veel ootab.
- **„Teie mängude DLC-d“ serveris:** aknata ütles leht alati, et Steamiga pole ühendust. Nüüd näitab see teie DLC-sid ka seal.
- **Iga DLC loeb:** üle 500 DLC-ga mängud lõigati ära, Train Simulatoril on neid ligi 900. Ja tuhandete soodustuste korral ei seisa aken enam sekundeid.
- **Valehäiret pole:** kui vahetate poe riiki, ei teatata enam igast DLC-st kui uuest soodustusest. Valikut, mida muudate vaatamise ajal, ei unustata enam.

- **Testid:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Parandatud – Idlemine tuleb pärast allalaadimist alati tagasi ja „Peata kõik“ jõuab iga küsimuseni Steamile
- **Ruumi tegemine lõpeb alati:** kui mõni Steami kaust enam ei vastanud, näiteks välja lülitatud võrguketas, võis idlemine jäädagi pausile. Nüüd kehtib alati teie määratud pikim aeg.
- **„Steami allalaadimised“ jätab vähem vahele:** väike värskendus, mis algas ja lõppes kahe vaatamise vahel, ilmub nüüd loendisse. Eiratud mängud loevad ikkagi, kui programm kontrollib, kas Steamil on tegemist, ja tagasi keeratud kell ei aja kiirust enam segi.
- **Valikud mõjuvad kohe:** jälgimise väljalülitamine lõpetab ka ruumi tegemise ega hoia arvutit enam ärkvel. Loendi säilitamise aeg kehtib kohe ja „Vaata kohe“ näitab oma tulemust ka siis, kui jälgimine on väljas.
- **„Peata kõik“ jõuab kõigeni:** see peatab nüüd ka lehe „Enam mitte müügil“ küsimused. Mõne muu valiku muutmine ei käivita enam uuesti teie Steami taseme omi. Kuni vahetate kontot või olete võrguühenduseta, jäetakse pood rahule.
- **„Enam mitte müügil“ küsib vähem:** kui pood jätab mängu oma vastusest välja, küsitakse seda uuesti kõige varem tunni pärast, mitte iga 30 sekundi järel. Poodi, mis tunneb ainult mõnda teie mängu, ei peeta enam muutunuks.
- **Märkmed jäävad:** kui mäng puudub teie teegist lühikest aega, hoitakse päeva, mil see poest kadus, 90 päeva alles.

- **Testid:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Parandatud – „Trofeekapp“ täitub ka saavutuste režiimita ja „Häbihunnik“ teab teie tegelikku tempot
- **„Trofeekapp“ ei jää enam tühjaks:** see tundis ainult mänge, mille saavutusi saavutuste režiim oli juba lugenud. Nüüd küsib see iga mängu kohta, ja hiljuti mängitud mängude kohta küsitakse igal vaatamisel uuesti.
- **Ka esimene loeb:** mängu esimene saavutus ja kõik äsja alustatud mängus ilmub nüüd viimaste hulka ja teadetesse. Varem ainult mängudes, millel mõni juba oli.
- **Vähem valehäireid:** üksik mäng, mille kohta Steam midagi ei ütle, ei jäta enam muljet, et teie profiil on privaatne. Tühi teek ei tühjenda enam kappi ja viiekümne 0,0% saavutusega mäng ei peida enam oma teisi.
- **„Peata kõik“ jääb kehtima:** valiku muutmine ei käivita enam küsimusi Steamile uuesti. Mis enne peatamist loeti, sellest teatatakse ikkagi.
- **„Häbihunnik“ hoiab kontod lahus:** kui muudate SteamID-d loendi lugemise ajal, ei satu ühe konto tunnid enam teise märkmetesse.
- **Tõesem tempo:** see, mida mängisite Steam Deckis või teises arvutis, loeb nüüd ka „Häbihunniku“ jaoks. Äsja kaasatud mängud saavad läbimisaja kohe ja aeg, mille sisestate loendi lugemise ajal, ei lähe enam kaotsi.

- **Testid:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Parandatud – „Tee ruumi“ ja „Mängupäevik“ ütlevad sama ja midagi ei kao küsimata
- **Kõikjal samad tegelikud tunnid:** „Tee ruumi“, „Mängupäevik“ ja „Mida ma täna mängin?“ arvavad idlemise nüüd ühtemoodi maha. Mängul, mida idleti pärast teegi laadimist, oli varem liiga vähe tegelikke tunde või paistis see olevat äsja mängitud.
- **Enne mängitud, hiljem idletud:** Steam hoiab ainult viimast kuupäeva. „Tee ruumi“ küsib nüüd päevikust, millal te päriselt mängisite, nii et sellist mängu ei pakuta enam puudutamata mänguna.
- **Alati enne küsimus:** mõlemad installitud mängude loendid küsivad nüüd, enne kui nad Steamile midagi saadavad, isegi kui varukoopia on olemas. Poolikut salvestuste varukoopiat ei loeta enam varukoopiaks. Steam küsib pärast veel ise.
- **„Peata kõik“ jääb kehtima:** telefonis lahti olev leht ei käivita lugemist enam kohe uuesti. Üle kümne minuti vanune loend loetakse uuesti, kui te seda vaatate, ja teek, mida Steam tunneb kahe nime all, loeb üks kord.
- **Päevik** leiab teie konto ka siis, kui see saab teatavaks alles hiljem, viskab liiga vanad seansid kohe ära ja täidab end ise, niipea kui teek on laaditud.
- **Telefonid:** telefon, mis mõnda lehte näha ei tohi, ei saa enam ka selle nuppe vajutada. See käib lehtede „Tee ruumi“ ja „Mängupäevik“, salvestuste, ekraanipiltide, Steami taseme, Steami kontrolli, hindade ja soovinimekirja kohta.

- **Testid:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Parandatud – Turvalisemad ekraanipiltide koopiad ja leebem Steami kontroll
- **Midagi ei asendata kunagi:** koopia kirjutatakse oma koha kõrvale, võrreldakse originaaliga ja alles siis saab see oma nime. Kui teine programm paneb samal hetkel sinna sama nimega faili, jäävad mõlemad alles.
- **Üks vigane pilt ei peata midagi:** ekraanipilt, mida ei saa lugeda, või mäng, mille kaust faile vastu ei võta, ei hoia enam teiste mängude pilte kinni. Täis ketast nimetatakse nüüd põhjusena.
- **Kaust:** „Kopeeri puuduvad uuesti“ teeb enne kindlaks, et kaust on kättesaadav, ja alles siis unustab midagi. Steami enda kausta sees olev kaust tuntakse ära ka siis, kui see kannab teist nime, näiteks lingi kaudu.
- **Steami kontroll küsib leebelt:** iga kahe päringu vahel on paus. Kui Steam ütleb, et seda on liiga palju, jäetakse see aadress 15 minutiks rahule, isegi kui käivitate kontrolli käsitsi.
- **Teine vaatamine** küsib ainult seda, milles kaheldi, mitte kõike uuesti. Poole peal peatatud küsimust ei loeta enam märgiks, et Steam on midagi muutnud.
- **„Peata kõik“** hoiab Steami kontrolli peatatuna ka siis, kui muudate kohe pärast seda mõnda selle valikut.

- **Testid:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Parandatud – Salvestused, mis jäävad kindlalt alles
- **Enne kontrollitud, siis loeb:** iga valmis varukoopia loetakse enne alles jätmist uuesti läbi. Tühi või kahjustatud ei kõlba enam varukoopiaks ja failid, mida ei saanud lugeda, nimetatakse.
- **Taastatakse kõik või mitte midagi:** varukoopiat kontrollitakse enne ja teie salvestused asendatakse alles siis, kui iga fail on valmis. Täis ketas ei jäta teid enam poole salvestusega.
- **Koristamine:** äsja tehtud varukoopia jääb alati, poolikud varukoopiad ei tõrju enam täielikke välja ja kaks Steami kontot ühes arvutis ei tõrju enam välja teineteise omi.
- **Väljalülitamine ja kolimine:** arvuti läheb magama või lülitub välja alles siis, kui äsja mängitud mäng on varundatud, ja kuni varukoopiate kaust on teel teise kohta, ootavad uued varukoopiad.
- **„Peata kõik“** lõpetab nüüd ka käsitsi alustatud varundamise, pärast pooleliolevat mängu. Peatatud pilk teie Steami tasemele ei alga enam pool minutit hiljem uuesti.
- **Soovihinnad:** teatatakse ära kingitavatest mängudest, enne esimest hinda seatud soov hoiab oma väärtuse ja pärast riigi vahetust kuulete pakkumistest jälle. Pikad soovinimekirjad saavad iga mängu madalaima hinna.
- **Steami tase:** kui Steami veebilehel on sisse logitud teine konto, ei lähe selle kaardid enam teie tasemega segamini.

- **Testid:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Parandatud – Peatatud jääb peatatuks
- **Kaardivalvur:** mängud, mille peatasite käsitsi või nupuga „Peata kõik“, puhkavad nüüd tõesti, kuni tuleb uusi kaarte. Varem võis valvur need kohe uuesti käivitada.
- **„Peata kõik“ ja väljumine** lõpetavad nüüd ka kaotatud 100% kontrolli ja makstud hindade lugemise. Katkestatud vaatamine tehakse hiljem järele, mitte ei loeta tehtuks, ja teade tagastustähtaja kohta ei lähe enam kaotsi.
- **Steami konto vahetamine:** ühe konto makstud hinnad ja kogumata kaardid ei ilmu enam teise juures ning teie olek sõpradele pannakse tagasi enne Steami sulgumist.
- **Tagastuskaitse:** kui kaardivalvur pärast konto vahetust jätkab, jätab see endiselt rahule mängud, mille saate tagasi anda.
- **Aus teade:** kui kaardivalvur jättis mänge välja, ei ütle see enam, et kõik kaardid on kogutud.

- **Testid:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Parandatud – Müüki ei katkestata enam poole pealt
- **Inventari müümine:** kuni teie asju müüki pannakse, jääb arvuti sisse, värskendused ootavad ja väljumine küsib enne. Enne Steami konto vahetamist lõpetatakse müük korralikult.
- **Müügi järelejäänud aeg:** see seisab, kuni teete müügis pausi või peate pakkumised enne kinnitama. Varem jooksis see edasi.
- **Peidetud mängud jäävad teadetest välja:** uudised ja kaotatud 100% ei nimeta neid enam ning arvud nuppudel klapivad loenditega.
- **Sõprade saavutused:** sõpru, kes oma tunde peidavad, loetakse jälle täielikult, nii et uued saavutused on näha. Steami tühja vastust ei loeta enam tähenduseks „saavutusi pole“.
- **Uudised:** vana postituse saab tagasi lugemata olekusse seada, ka tuhandete postituste korral.

- **Testid:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Parandatud – Muudatuste logi näitab jälle õigeid tekste
- **Pärast vanalt 5.x-ilt üleminekut:** muudatuste logi aken näitas vanemate versioonide tekste, millel oli kunagi sama number. Programm märkab selliseid jääke nüüd ise ja laadib õiged tekstid. Ka automaatsed värskendused ei jää enam ununenud märke pärast välja.
- **Vihje „kuvatakse inglise keeles“** ilmub nüüd ainult versioonide juures, kus midagi on tõesti inglise keeles.
- **Uus nupp „Kustuta ja ehita uuesti“** versioonide loendi all: see kustutab ainult muudatuste logi salvestatud tekstid ja laadib need uuesti. Sätteid ja mänguaegu ei puudutata ning internetita jäävad vanad tekstid alles.
- **Testid:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Lisatud – Brauserilaiendus: hind ja madalaim hind poelehtedel
- **Hind ja madalaim hind:** mängu poelehel, mida teil veel pole, näitab kast tänast hinda, kõigi aegade madalaimat hinda koos päevaga ja seda, kui kaugel need teineteisest on. Madalaima hinna juures läheb see roheliseks. Selleks on vaja oma tasuta IsThereAnyDeali võtit programmi hinnasätetes.
- **Ilma võtmeta:** kast näitab madalaimat hinda, mida programm on ise näinud, ja mis ajast see jälgib. See ei väida, et see oli kõigi aegade madalaim.
- **Seatav:** lülitage see programmis või laienduses välja, näidake seda ka oma mängudel ja valige, kui lähedal madalaimale hinnale kast roheliseks läheb.
- **Valuutad:** hindu zlottides, frankides, Kanada dollarites ja paljudes muudes tuntakse nüüd sellistena ära, mitte ei peeta eurodeks või USA dollariteks.
- **Testid:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Parandatud – Mänguaja plaanid ei jää enam kinni
- **Plokid valikuga „nagu esitusloend ütleb“:** kui esitusloend sihtis tunnihinda või mängu läbimist, ootas plokk igavesti ja midagi ei käivitunud. Nüüd see käib ja sätted näitavad sobivaid valikuid.
- **Uus siht kehtib igale mängule:** pärast tundide suurendamist, plaani vahetamist või uut täringuviset jäid juba läbitud mängud olekusse „valmis“. Nüüd käivad need edasi uue sihini.
- **Vanemad telefonirakendused ja käsurida:** tundide muutmine muudab ainult tunde. Varem võis see ploki teist liiki teha.
- **Aknata (server):** telefonist tulnud plaan, mille siht on hind, laadib oma hinnad nüüd kohe.
- **Järelejõudmise kalkulaator:** vastu võetakse ka Steami lingid, milles on „=“.

- **Testid:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Turvalisus – Turvaleiud kontrollitud ja augud suletud
- **Kaustad (Linux):** suhtelist teed muutujas `XDG_CONFIG_HOME` või `XDG_DATA_HOME` nüüd eiratakse, nagu standard ütleb. Varem võisid sätted ja võti sattuda suvalisse kausta, kust programm käivitati.
- **Teed väljastpoolt:** süsteemimuutujatest tulevad kaustad, Steami kaust ja Steami teek läbivad nüüd ühe ühise kontrolli, mis võtab vastu ainult täielikud teed. Teie andmed jäävad sinna, kus need on.
- **Sisselogimisbrauser (Linux, macOS):** enne sisselogimist suletakse ainult selle programmi maha jäänud sisselogimisbrauser. Varem võis pihta saada ka teine programm, mille käsus oli sarnane tee.
- **AppImage:** käsurida käivitab end uuesti ainult päris `.AppImage` failist.
- **Steam Decki plugin:** kaks teatatud auku ehitustööriistas on suletud. Plugin ise on sama.

- **Testid:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Lisatud – Sama suured loendid igas režiimis ja ainult terved read
- **Üks suurus:** mänguaja, saavutuste ja tasuta pakettide loendid on nüüd täpselt sama kõrged, nii et vahetades ei hüppa midagi. Soovi korral kehtib see kõigil suure loendiga lehtedel.
- **Suum, mis haakub:** iga samm näitab täpselt ühe rea rohkem või vähem ja read täidavad loendi. All ei lõigata enam ühtegi rida pooleks, mis suuruses aken ka poleks.
- **Rida-realt:** kerimine peatub alati terve rea juures, nüüd ka pärast kerimisriba lohistamist. Loendi lõpp on samuti terve rida.
- **Ühes kohas seatav:** *Sätted → Välimus → Loendite suurus ja terved read*. Seal valite ka kindla ridade arvu kõigile režiimidele, read suumisammu kohta ja read hiireratta klõpsu kohta.
- **Testid:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Muudetud – Kohakütt: kohad ja tunnid ühes loendis ja arvukaardid üleval
- **Üks loend kahe asemel:** järgmised kohad ja eesmärgid tundides on ühes loendis, tundide järgi. Iga rida näitab kohta ja tunde kõrvuti. Eesmärgi, näiteks 20 000 h juures näete ka, millisele kohale see viib (≈ = hinnanguline).
- **Kergem risti lugeda:** iga teine rida on varjutatud ja hiire all olev rida tõuseb esile. *Sätted → Kohakütt → Varjuta kohtade ja eesmärkide loend* pakub ridu, veerge, mõlemaid või mitte kumbagi.
- **Ülevaade enne:** kaardid nimetuste, kogu mänguaja, konto väärtuse ja saavutustega on nüüd kohaküti kohal. Selle saab välja lülitada (*Näita kohaküti kohal arvukaarte*).
- **Parem hinnang:** kiire või aeglane tõus ei moonuta enam kohti esisaja lähedal ja iga rida kasutab loendi kohal näidatud tempot.
- **Testid:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Lisatud – Seadistusabiline: samm-sammult läbi kõige tähtsamate sätete
- **Esimesel käivitamisel** küsib see ühe küsimuse korraga, üheksas lühikeses sammus: keel, Steami konto, mänguaeg, välimus, telefon, AI, pildid ja mida akna sulgemine teeb. Head soovitused on juba valitud või märgitud „soovitatav“.
- **Midagi pole kohustuslik:** „Jäta vahele“ sulgeb selle igal ajal ja kõike saab hiljem sätetes muuta. Neid, kes programmi juba kasutavad, ei tülitata. Selle leiate igal ajal uuesti sätetest jaotisest „Üldine“.
- **Araabia keel:** valikute ringid on nüüd paremal ja nende teksti ei lõigata enam ära.
- **Testid:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Muudetud – Kaugjuhtimine telefonist: kõik ühel selgel lehel, ühe QR-koodiga
- **Kolm sammu ülalt alla:** lülitage sisse, valige, kus te telefoni kasutada tahate, siduge see. Teie seotud telefonid on kohe all. Kõik harva vajalik on jaotises „Täpsemalt“.
- **„Ainult kodus“ või „Kodus ja teel olles“:** Cloudflare pole enam teine maailm teie Wi-Fi kõrval, see tuleb sellele lisaks. Kodus käib kõik edasi Wi-Fi kaudu.
- **Üks QR-kood kahe asemel:** leht näitab alati seda, mis teie valikuga sobib. Valikuga „Kodus ja teel olles“ skannite selle üks kord, siis vahetab telefon Wi-Fi ja postkasti vahel ise.

## [2.8.8] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Muudetud – Kohakütt: lihtsad pöördloendused, teine eesmärk ja kogusumma päevades
- **Paanideta pöördloendus:** aeg järgmise eesmärgini on nüüd kirjutatud nagu kogu mänguaeg, ühe lihtsa reana: 3 päeva · 21 h · 47 min · 49 s. Kogu ala on kokkuvõtlikum.
- **Kaks eesmärki korraga:** järgmise eesmärgi kõrval jookseb teine pöördloendus kauge eesmärgini, 100 000 tundi, kui te seda ei muuda (*Sätted → Kohakütt → Teine eesmärk selle kõrval, tundides*, 0 = väljas). Kitsas aknas on need kaks teineteise all.
- **Kogusumma päevades:** kogu mänguaja all loete „= kokku 730,4 päeva“. See on sama aeg teisendatuna, liita pole midagi. Soovi korral jagatakse see päevadeks, tundideks, minutiteks ja sekunditeks või lülitatakse välja (*Arvuta kogu mänguaeg selle all päevadeks*).
- **Testid:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Lisatud – Brauserilaiendus, mis näitab Steami lehtedel, kui kaugel mäng siin on
- **Kast mängu lehel:** poes, kogukonnas ja kogumiskaartide juures näete tunde, sihti, saavutusi ja seda, kas mäng käib. Üks klõps käivitab või peatab selle. Kui see on teie tasuta mängude loendis, ütleb kast seda.
- **Väikesed märgised piltidel:** otsingus, loendites ja avalehel kannab iga teie teegi mäng oma tunde. ▶ = käib, ✓ = siht täis.
- **Ikoon brauseris:** see näitab, mitu mängu käib. Klõpsake seda, et neid näha, üksikuid peatada ja mänguaega käivitada või peatada.
- **Kuidas selle saab:** Sätted → Brauserilaiendus → „Seadista laiendus“ näitab kolme sammu. See töötab Chrome’is, Edge’is, Brave’is, Operas, Vivaldis ja Firefoxis. Laiendust pole veel brauserite poodides, nii et laadite selle kaustast; pärast programmi värskendamist uuendab see end ise. Firefox unustab selle sulgemisel.
- **Privaatne:** see räägib ainult sama arvuti programmiga, oma võtmega. See ei näe ei paroole ega teie Steami sisselogimist ega saa saavutusi avada. Soovi korral tohib see ainult vaadata.
- **Testid:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Parandatud – Setup ei anna enam alla programmi pärast, mis on juba lõppenud
- **Jäägid ei peata Setupit:** vahel hoiab Windows lõppenud programmi oma loendis järgmise taaskäivituseni. Setup püüdis seda sulgeda, ei saanud ja peatus midagi muutmata. Nüüd märkab see, et programm on lõppenud, ja jätkab.
- **Ebaõnnestumine näeb selline välja:** viimasel lehel on nüüd rist, teksti „Valmis“ asemel „Ebaõnnestus“, põhjus ja see, mida teha.
- **Lühemad failinimed:** allalaadimiste nimedes pole enam osa „Python-Tkinter“. Ainult kaks värskendusfaili hoiavad seda, sest vanemad versioonid otsivad seda. Väljalaske leht näitab neid ilma selleta.
- **Uued installid** lähevad kausta „Steam Idle Automation“. Olemasolevad jäävad sinna, kus need on.
- **Testid:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Parandatud – Üks kirje Windowsi tegumiribal ja menüüs Start
- **Tegumiriba sätetes pole enam jääke:** kirjed nagu „SteamIdleAutomation.exe.sia-old7“ eemaldatakse. Need tulid vana akna värskendustest. Teiste programmide kirjeid ei puudutata.
- **Ikoon jääb sisse lülitatuks:** kui lülitasite selle tegumiriba sätetes sisse ja Windows selle unustab, lülitab programm selle uuesti sisse. Kui lülitate selle välja, jääb see välja. Uus säte: „Hoia ikoon tegumiriba sätetes sisse lülitatuna“.
- **Üks otsetee nimega „Steam Idle Automation“:** menüüs Start, töölaual ja installitud rakenduste all pole enam „Python/Tkinter“. Installitud koopiad nimetavad end ise ümber. Desinstallite Windowsi installitud rakenduste loendist.
- **Testid:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Parandatud – Enesehävituse režiim Macis
- **Maci mälu on tagasi:** punane hoiatus ja logi näitavad nüüd ka Macis vaba ja kogu mälu ning protsessori koormust. Varem oli seal ainult kriips ja piir „Hädapidur“ ei rakendunud kunagi.
- **Pärast krahhi:** rakendus märkab nüüd ka Macis, kas taaskäivitati kogu arvuti või tegi krahhi ainult rakendus.
- **Testid:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Lisatud – Steam Replay aasta ülevaates
- **Kuues leht „Steam Replay“:** aasta ülevaade näitab nüüd ka seda, mida Steam ise luges: tunnid, mängud, saavutused, järjestikused päevad, tunnid kuus ja enim mängitud mängud, selle kõrval, mida rakendus kirja pani.
- **Midagi pole hinnatud:** Steam loeb 1. jaanuarist 14. detsembrini kõigis teie seadmetes, rakendus ainult seda, mille see selles arvutis käivitas. Leht ütleb seda. Kui Steam arve ei anna, ütleb see, miks, ja nupp avab Replay Steami enda lehel.
- **Aus märkus:** lugemist prooviti päris avalike Replaydega. Privaatne Replay vajab teie Steami sisselogimist või teie Web API võtit; seda on seni proovitud ainult jäljendatud Steamiga.
- **Testid:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Parandatud – Valed pealkirjad sätetes
- **Õiged nimed on tagasi:** „Seotud telefonid“ kandis nime „Hinnaajalugu“ ja „Steami sisselogimine telefoniga“ nime „Esitusloendid“, kumbki vale selgitusega. Kaks rakenduse osa olid kasutanud sama sisemist nime eri tekstide jaoks.
- **Enam ei saa korduda:** uus test leiab sisemised nimed, mida kasutatakse kaks korda.
- **Enesehävituse režiim:** kui sulgete punase hoiatuse, visatakse selle käivitusvõti kohe ära. Seni kehtis see, kuni aken oli hajunud.
- **Testid:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Lisatud – Vahetage üleliigseid kogumiskaarte sõpradega
- **„Kaardivahetused“ inventaris:** rakendus võrdleb teie üleliigseid kaarte sõprade avalike inventaridega ja loetleb vahetused üks ühe vastu, alati sama mäng ja sama liik. Teisi inimesi saate lisada nende vahetuslingiga.
- **See ainult vaatab:** rakendus ei saada, võta vastu ega kinnita kunagi pakkumist. See näitab täpset loendit ja avab brauseris Steami vahetuslehe; pakkumise panete kokku, saadate ja kinnitate ise. Vestluse jaoks on sõnum kopeerimiseks valmis.
- **„Vaheta kaarte“ sätetes:** mida kumbki teist tohib saada, mitu koopiat jääb, läikivad kaardid, valmis märgid, hinnapiir, vahele jäetavad mängud ja paus kahe inventari vahel. Kitsas aknas näitab inventar nüüd äralõigatud vahekaartide asemel loendit.
- **Testid:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Parandatud – Harv krahh akna avanemisel või sulgumisel
- **Mälu koristatakse alati õiges kohas:** alates versioonist 2.2.8 koristab mälu akna lahtioleku ajal ainult see lõim, mis akent joonistab. Käivitumise ja sulgumise ajal võis seda siiski teha mõni teine lõim ja võtta lahti akna, mis polnud tema oma. Nüüd kehtib reegel esimesest aknast päris lõpuni.
- **Miks see on värskenduste jaoks tähtis:** vana versioon annab sulgudes kõik uuele üle. Krahh sel hetkel oleks võinud üleandmise peatada.
- **Testid:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Lisatud – Hinnaalarmiga jälgimisloend Steami turu jaoks
- **„Jälgimisloend“ inventaris:** pange esemeid sinna paremklõpsuga, oma inventarist või kogu turult või turulehe lingiga. Igaühele valite madalaima ja kõrgeima soovihinna, tõusu või languse protsentides, ajavahemiku ja oma kontrollivahe.
- **See ainult teatab:** alarm ei osta ega müü kunagi midagi ja küsib Steamilt ilma teie sisselogimiseta. See heliseb üks kord, on uuesti valmis, kui hind on tagasi läinud, ja jõuab arvutisse ja telefoni. Vaiksel ajal ootab see, kuni see läbi on.
- **„Hinnaalarm“ sätetes:** kui sageli see kontrollib, milline hind loeb, mitu kontrolli järjest on vaja, meeldetuletused, vaikne aeg ja paus kahe küsimuse vahel. Suure koormuse korral aeglustab see ise.
- **Testid:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Saavutuste rühmad eesmärkidega
- **Vahekaart „Rühmad“:** paremklõpsake mängu → saavutused → „Rühmad“. Iga värskendus, DLC või klass, mille Steam rühmana loetleb, saab oma rea ribaga, sellega, mis on veel ees, ja sellega, mis on kättesaamatu.
- **Eesmärk rühma kohta:** 50%, lihtne arv või 0, et rühm rahule jätta. „Ava kuni eesmärgini“ avab täpselt nii palju, vaikimisi kõige levinumad enne.
- **Käitus peab sellest kinni:** kui iga rühm on oma eesmärgi täitnud, märgitakse mäng tehtuks ja selle koht läheb järgmisele. Uus eesmärk avab selle uuesti.
- **Ka käsitsi:** puuduva DLC saavutused ja arhiivitud saavutused on märgitud 🧩-ga ja jäävad välja, kui avate neid ise, nagu käitus juba tegi.
- **Aus tulemus:** programm vaatab pärast salvestamist uuesti järele ja ütleb, mitu Steam välja jättis, tagasi lükkas või tagasi võttis.
- **Testid:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Lisatud – Steamist mitte pärit mängude salvestused, turvalisemad registrisalvestused
- **Steamist mitte pärit mängud:** vahekaart *Salvestused* leiab nüüd ka nende mängude salvestused, mille olete ise Steami lisanud, ja teie nimetatud kaustades olevate mängude omad. See otsib neid Ludusavi andmebaasist (umbes 2700 mängu, mida Steamis pole, lisaks need, mis on olemas ka mujal).
- **Oma mängud:** kõige jaoks, mida ükski loend ei tunne, sisestage nimi ja valige kaustad või failid. Varundamine ja taastamine töötavad nagu iga teise mängu puhul. Terveid kettaid ja kaustu nagu Dokumendid vastu ei võeta.
- **Registrisalvestused taastatakse turvaliselt:** enne taastamist varundatakse nüüd ka praegused registrivõtmed ja küsimus loetleb need. Kirjutatakse ainult võtmeid, mille andmebaas sellele mängule omistab; kõik muu varukoopias jääb välja. Kui üks osa varukoopiast on katki, ei muudeta üldse midagi.
- **Enam pole pooli väärtusi:** Unity mängud salvestavad mõned arvud ebatavalises vormis, mille varukoopiad varem pooleks lõikasid. Nüüd hoitakse neid baidi täpsusega. Uued valikud: ka kõigi kasutajate võtmed, hoia uuemad väärtused või taasta täpselt, suurusepiir. Linuxis Protoni kaudu käivate mängude registrisalvestused pole veel kaetud.
- **Testid:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Parandatud – Aken seisis, kuigi tegemist oli ainult taustal
- **Tasuta paketid:** leht luges Steami pikka pakettide loendit ikka ja jälle akna enda sees. Nüüd toimub see taustal ja ainult siis, kui Steam on loendit muutnud.
- **Inventar ja statistika:** hinnad pärast tasusid arvutatakse üks kord hinna, mitte üks kord rea kohta. Statistika loetakse akna kõrval.
- **Ükski mäng ei lähe värskenduse ajal kaotsi:** kui Windows või mõni koristusprogramm oli ajutise kausta tühjendanud, ei saanud üksikuid mänge uuele versioonile üle anda. Nüüd luuakse kaust lihtsalt uuesti.
- **Logi nimetab süüdlast:** kui aken ei vasta üle 1,5 sekundi, märgib logi ka, millisel teisel programmi osal oli tegemist.
- **Testid:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Parandatud – „19 pole veel laaditud“, kuigi kõik oli olemas
- **Õigesti loetud:** otsevoo paketid ja tasuta DLC-d olid loendis, kuid mitte laaditute arvus. Nii küsis leht pakette, mida ükski klõps laadida ei saanud. Nüüd loeb kõik, mis on loendis, ja midagi puudub ainult siis, kui otsing on tõesti pooleli.
- ***Laadi KÕIK* vastab:** kui pakette parasjagu lisati või programm ootas Steami, ei näidanud klõps sellel üldse midagi. Nüüd ütleb lühike teade tulemuse.
- **Testid:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Uus – Iga mäng toob oma tasuta DLC-d kaasa
- **Enne mäng, kohe selle järel DLC-d:** iga kord, kui mäng lisatakse, küsib programm Steamilt, millised selle DLC-d on tasuta, ja paneb need järgmisena järjekorda. Nii on põhimäng juba olemas ja „vajab põhimängu“ neil enam ette ei tule.
- **Mängud, mis teil juba on:** need käiakse läbi taustal ja uuesti 14 päeva pärast. Leitu on loendis koos saavutuste arvuga. Kõik, mis maksab raha, jäetakse kõrvale.
- **Tasuta, kuid ainult Steami kaudu:** mõnel tasuta DLC-l pole veebis paketti, nii et selle saab lisada ainult Steam ise. Loend hoiab need jaotises *Vahele jäetud*, paremklõps avab need Steamis ja soovi korral teeb programm seda ise.
- **Teie valik:** üheksa valikut uues kastis *Teie mängude tasuta DLC-d*: millised mängud, mis läheb ette, mida lisatakse ilma nuputa *Käivita*, teated ja kui sageli uuesti vaadatakse.
- **Testid:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Parandatud – Kinni jäänud 244 / 1001 juures: ülejäänu kuulub DLC-le
- **Käitus liigub edasi:** Steam ei ava selle DLC saavutusi, mida teie kontol pole, ja programm koputas ikkagi igaühe uksele. Nüüd küsib see enne Steamilt, jätab need välja, märgib mängu tehtuks, kui kõik muu on tehtud, ja annab koha järgmisele. Arendaja arhiivitud saavutused jäetakse samuti välja.
- **„Puuduvad DLC-d“:** nupp saavutuste loendi kohal näitab iga sellist DLC-d koos mängu, saavutuste arvu ja hinnaga. Tasuta DLC avaneb ühe klõpsuga Steamis; programm ei osta ega lisa kunagi midagi ise.
- **Tuleb ise tagasi:** kui DLC on kontol, 10 minutit pärast seda, kui selle Steamis avasite, või 7 päeva pärast on mäng jälle avatud. Seda kõike saab seada või välja lülitada.
- **Pausi pärast keeldumist pole:** kui Steam lükkab saavutuse tagasi, ei oota programm enam enne järgmist.
- **Testid:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Lisatud – Kogu turu hinnaajalugu
- **„Kogu turu hinnaajalugu“ (vaikimisi väljas):** laadib, mida iga umbes 460 000 esemest on maksnud selle algusest saadik: enne teie enda esemed, aeglaselt ja ilma teie sisselogimiseta. Selleks kulub umbes kuus kuni seitse nädalat tööaega ja umbes pool gigabaiti; programm arvutab mõlemad enne algust välja. See jätkub pärast iga taaskäivitust, seda saab peatada ja see ootab, kuni teie inventar või turuloend laadib. Ulatus, järjekord, ajavahemik, tempo ja suurus on valikud.
- **„Kui sageli värskendada“:** teie enda esemetel (iga päev) ja kogu turul (iga 7 päeva järel, varem 30) on nüüd kummalgi oma vahe, igapäevasest iga-aastaseni või ainult käsitsi. Enne kui kogu turgu iga päev laaditakse, hoiatab programm teid arvudega: umbes 14 GB allalaadimist kuus.
- **Üks kord laaditud, edasi tasuta:** pärast seda lisab iga turuloendi värskendus uue hinna. Turu vaates on 30 päeva veerg ja graafik avaneb ilma Steamilt uuesti küsimata.
- **Testid:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Muudetud – Kõik vahemälu sätted ühes kohas
- **Kõik jaotises Sätted → „Vahemälu ja Steami kataloog“:** inventari, ajaloo, turuhindade, mängukomplektide, ProtonDB, läbimisaja, saavutuste määrade, pere, edetabelite, pingide ja piltide valikud olid laiali teistel lehtedel ja akendes. Nüüd on need siin, teemade kaupa; kõik teie väärtused jäid samaks.
- **Kiiresti leitav:** nupud ülal hüppavad iga teema juurde. Sätete otsing leiab ka teie esemete ajaloo ja tulemus viib otse õigesse kohta.
- **Ajalugu on lihtsam laadida:** selle valikute kõrval on nupud selle avamiseks, inventari kohe lugemiseks ja hinnaajalugude laadimiseks. Vanadesse kohtadesse jääb nupp, mis viib vahemälu sätetesse.
- **Testid:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Parandatud – Hangumised inventari laadimisel
- **Enam ei seisa:** suure inventari korral võis aken hindade või hinnaajalugude laadimise ajal ikka ja jälle sekunditeks seisma jääda. Loendi täitmine on meie mõõtmises 1137 reaga nüüd umbes 14 korda kiirem ja midagi ei arvutata, kui lahti on teine leht.
- **Steami turg ütleb, miks see ootab:** see teeb pausi, kuni teie inventar Steamilt küsib, kuid näitas ainult teksti „Steamilt küsimine, millistel mängudel on turg“. Nüüd ütleb see, et ootab ja et midagi pole kaotsi läinud.
- **Pärast taaskäivitust kohe edasi:** see jätkab kohe salvestatud kohast, ilma mängude loendit uuesti küsimata.
- **Testid:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Selgemad sätted:** kõige automaatne uuesti laadimine kannab nüüd nime „Värskenda automaatselt“, nii Steami turu kui ka komplektpakkumiste puhul. Värskendamine ei kustuta seal midagi. Ka vale ainsusega tekstid on ajalugu. Turu kaart ütleb ka, millist mängu see loeb: see alustab Steamist endast.
- **Testid:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Lisatud – Logiraamat inventarile
- **Igal esemel on ajalugu (vaikimisi väljas):** kui see on sisse lülitatud, märgib iga inventari lugemine kuupäeva ja kellaajaga, mis on uus, kadunud, rohkem, vähem, kallim või odavam. Mäng, mille inventari Steam välja ei anna, ei loe kadunuks. Aega enne sisselülitamist tagantjärele täita ei saa.
- **„Ajalugu“:** uus vaade loetleb kõik muudatused; „Mis ühel päeval olemas oli“ näitab, mis teil mis tahes päeval oli ja mis see siis väärt oli. Paremklõpsake eset ja valige „Arv ja hind ajas“, et näha selle graafikut, loendit ja CSV-eksporti.
- **Teie valite, kui kaua:** 3, 7, 14 või 30 päeva, 3 või 6 kuud, 1 aasta, kõik või teie enda päevade arv; kõigi esemete või ühe jaoks. Lühem aeg küsib enne, kui vanemad kirjed kustutatakse. Inventari saab lasta iga 24 tunni järel ise lugeda, nii et ükski päev ei jää vahele.
- **Hindade ja väärtuse graafikud** pakuvad nüüd ka 3, 7 ja 14 päeva ning 6 kuud.

### Parandatud – Harv krahh
- **Hangumise otsimine võis põhjustada krahhi:** alates versioonist v2.3.9 märgib logi, kuhu aken kinni jäi. Sinna vaatamine võis hoida akna pooleldi joonistatud osa liiga kaua elus ja programm võis krahhi teha. Nüüd loeb see ainult kaasa.
- **Testid:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Parandatud – Aken ootas vahemälu
- **Muudatuste logi ilma pausita:** see oli kogu aeg vahemälus, kuid avamine pidi ootama, kuni teine programmi osa oli suure loendi salvestamise lõpetanud, mis võis varsti pärast käivitamist võtta sekundeid. Nüüd loetakse seda akna kõrval.
- **Lugemine ei seisa enam salvestamise järjekorras:** see kehtib iga vahemälus oleva loendi kohta, näiteks hinnad, paketid ja teek.
- **Logi ütleb, kuhu see kinni jäi:** kui aken ei vasta üle 1,5 sekundi, märgib logi, mida see parajasti tegi.
- **Testid:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Lisatud – Inventar mäletab kõike
- **Sisu ja hinnad jäävad:** inventari leht avaneb kohe sellega, mida see viimati teadis, isegi võrguühenduseta või sisselogimata. Vanad hinnad muutuvad kadumise asemel halliks. Vana hinnaga ei müüda kunagi midagi; enne küsitakse Steamilt uuesti.
- **„Hinnaajalugu“:** paremklõpsake eset, et näha selle graafikut müüdud tükkidega, 30 päeva suundumuse veergu ja CSV-eksporti. „Väärtus ajas“ näitab, mis teie inventar päev-päevalt väärt oli.
- **„Kogu turg“ (vaikimisi väljas):** paneb umbes 460 000 eset koos hinna ja pakkumistega vahemällu ja muudab need otsitavaks. See küsib aeglaselt ja ilma teie sisselogimiseta, jätab oma koha meelde ja seda saab peatada. Kõik piirid on valikud.
- **Testid:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Parandatud – Leitud igapäevase kasutuse logist
- **Kasutuses olev fail ei loe enam kahjustatuks:** kui viirusetõrje või sünkroonimisprogramm hoidis sätete faili hetkeks kinni, läks programm tagasi vanema varukoopia juurde. Nüüd ootab see veidi ja loeb faili uuesti.
- **Mängud, millest Steam keeldub:** ilma litsentsita teie kontol lõppesid need igas käituses veaga. Kui Steam keeldub mängust kaks korda, kuigi see on võrgus, jäetakse see nüüd mõneks ajaks välja ja küsitakse hiljem uuesti.
- **Inventar ja turg:** kui Steami kogukond teie sisselogimist ei tunne, näitab inventari leht nüüd nuppu, mis teid sinna viib. Programm ei oota ka enam ikka ja jälle kuni 20 sekundit.
- **Sündmuste abiline:** pärast järjekorra viimast mängu annab see Steamile hetke soodusmüügi eseme lisamiseks, enne kui see selleks päevaks lõpetab.
- **Testid:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Muudetud – Ainult üks aken
- **Klassikaline aken on kadunud:** selle joonistas Tkinter, mis hakkis. Kes seda kasutas, saab pärast värskendust uue akna (Qt), ilma et peaks midagi tegema; sätted ja käivad mängud jäävad. Tagasi saab minna värskendusakna vanemate versioonide või hüvastijätuväljalaskega.
- **Nüüd ka uues aknas:** nupp tasuta IsThereAnyDeali võtme jaoks, „32/32 täis“ ülal, vihje, kui API võti on vale pikkusega, teade, kui salvestamine ebaõnnestub, ja rohkem ridu logis.
- **Harv krahh kohe pärast käivitamist:** mälu koristab nüüd ainult lõim, mis akent joonistab, ja mitte kunagi keset joonistamist. See oli kõige tõenäolisem põhjus.
- **Testid:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Parandatud – Pakettide otsing
- **Vanad paketid kaovad:** kui paketikataloog oli esimest korda täielik, võis pakettide otsing edasi näidata aegunud pakette. Nüüd kaovad need kohe.
- **Testid:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Parandatud
- **Sätted uues aknas:** kokku volditud ploki *Täpsemalt* all olevad valikud kadusid koos sellega, näiteks vahemälude tabel. Nüüd on need jälle näha.

- **Testid:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Lisatud – Filtreerige mänguaja loendit
- **Vahekaardid mänguaja loendi kohal:** *Kõik*, *Tegemata*, *Valmis* ja *Vahele jäetud*, igaüks oma mängude arvuga, täpselt nagu saavutuste ja tasuta pakettide juures. Klassikalises ja uues aknas.
- **Alati reaalajas:** mäng, mis jõuab sihini, liigub ise vahekaardilt *Tegemata* vahekaardile *Valmis*. Valitud järjekord jääb ning mänguaeg ja saavutused jätavad kumbki oma vahekaardi meelde.
- **Testid:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Lisatud – Arvuti valgustus akna värvides
- **Klaviatuur, hiir, ventilaatorid ja mälu löövad kaasa:** need näitavad samu liikuvaid värve nagu akna jooksev valgus, sellega samas taktis. Aeglane komeet libiseb lambilt lambile, mitte ei hüppa.
- **Kaks viisi, midagi pole vaja installida:** OpenRGB kaudu, kui te seda juba kasutate (lülitage seal sisse „SDK Server“), muidu Windowsi dünaamilise valgustuse kaudu, mis töötab ainult siis, kui aken on ees.
- **Vana valgustus tuleb tagasi:** kui lülitate selle välja, kui programm sulgub ja pärast krahhi järgmisel käivitamisel. Värve ei kirjutata kunagi seadmete mällu.
- **Vaikimisi väljas, palju valikuid:** efekt, värvid, suund, kiirus, heledus, üks valgus läbi kõigi seadmete või igaühel täisring, ainult mängude käimise ajal ja linnuke iga seadme jaoks. Mõlemas aknas.
- Katseline: päris RGB-seadmetega pole veel katsetatud. Kas see teil töötab või mitte, palun andke meile sellest teada GitHubi probleemiteates (issue).
- **Testid:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Täiustatud – Uus aken töötab sujuvalt
- **Kujundused ja lehed:** uus kujundus ei hanguta enam akent. Mida te näete, muutub kohe, ülejäänu järgneb. Lehed ja menüüd avanevad aeglase animatsioonita ning suured sätete rühmad ehitatakse jupikaupa üles.
- **Jooksev valgus:** aeglane komeet libiseb nüüd ühtlaselt, mitte ei liigu jõnksudega.
- **Loendid:** kõik käivad mängud on rohelised. Klõps tühjal kohal eemaldab märgistuse ja märgistus jääb oma mängu juurde, kui loend lüheneb või pikeneb. Enter avab märgitud mängu, mängu menüü ütleb, kui litsents puudub, ja AppID kopeerimist kinnitatakse.
- **Testid:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Täiustatud – Enne aken, kõik muu pärast
- **Aken ei hangu enam pärast käivitamist:** peidetud sätete leht kujundati varem igal käivitamisel ja blokeeris akna, kuni teeki loeti. Nüüd toimub see lehe avamisel. Katses 8-sekundilise teegiga kahanes pikim hangumine 8 sekundilt poolele sekundile (Linux).
- **Üksteise järel:** käivad mängud ja ülevaade tulevad esimesena. Steami sisselogimine, Steami kataloog ja profiili kontroll järgnevad ükshaaval. Teek ei oota ka enam kuni 20 sekundit nähtamatut brauserit, mis sisselogimist uuendab. Saate valida *Kõik korraga* ja seada pausid jaotises „Üldine“ (uus aken) või „Lisad“ (klassikaline aken).
- **Parandatud – vahetult enne värskendust antud käivitus läks kaotsi:** kui vajutasite käivitamisnuppu ja programm taaskäivitus värskenduse jaoks, kuni teeki veel loeti, ei teadnud uus versioon sellest. Nüüd alustab see käitust. Pärast värskendust loetakse teeki üks kord kahe asemel.
- **Parandatud – suletud aken lõpeb nüüd päriselt:** ühes arvutis jäi klassikalise akna programm pärast sulgemist nähtamatult alles ja hoidis tunde 2 GB kinni. Nüüd lõpeb see kohe pärast salvestamist, nagu uus aken.
- **Testid:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Täiustatud – Veerand mälust
- **Palju vähem RAM-i:** kogu Steami kataloogiga (317 000 rakendust) vajas aken 1393 MB, nüüd 331 MB (mõõdetud Linuxis).
- **Teie valite:** jaotises „Vahemälu ja Steami kataloog“ on *Automaatne*, *Kõik RAM-is* ja *Ainult aktiivne osa* (samas katses 210 MB). *Automaatne* hoiab kõike alates 24 GB sisseehitatud RAM-ist; piiri ja alles jäävate rakenduste arvu saab seada. Valikuga *Ainult aktiivne osa* võtab filtritega poeotsing paar sekundit.
- **Kergemad mänguprotsessid:** iga mängu väike protsess ei laadi enam sätteid. 32 mänguga korraga tuleb sellest kokku päris palju.
- **Testid:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Parandatud
- **Uus aken ja serverirežiim:** vastus „Jah“ käiva serverirežiimi lõpetamiseks ei teinud midagi muud, kui väitis, et see on lõppenud. Nüüd lõpeb see päriselt.

## [2.0.1] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Parandatud – Qt
- **Uus aken (Qt) hangub palju harvemini:** taustatöö astub nüüd kõrvale, kuni aken joonistab.
- **Testid:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Lisatud – Aasta ülevaade
- **Teie arvuti isikutoimik:** nupp *Aasta ülevaade* statistika lehel avab viie lehega toimiku: Tööajakaart, Vahetused, Tööülesanded, Autasud, Soovituskiri. Iga lehe saab pildina salvestada.
- **Ainult tõendatu:** see loeb kirja pandud käitusi ja Steami avamisaegu, ei hinda midagi ja ütleb, mis päevast alates andmeid on. Esimesel käivitamisel loeb see vanemad käitused programmi enda logist. Mitme Steami konto korral jätab see selle vahele, sest logi ei ütle, kelle käitus see oli.
- **Kuus valikut:** näiteks mängude arv loendis, mängunimede peitmine või kuivad laused silmapilgutuse asemel.
- **Testid:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Parandatud – Vahemälude loend
- Klõps vahemälude loendis real *Siltide nimed* või *Töökoja nimed ja versioonid* näitab jälle, milleks see vahemälu on, mitte ei näita tühjust.
- **Testid:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Parandatud – Aken jääb oma monitorile
- **Pärast värskendust minimeeritult:** väike aken võis pärast avaneda põhimonitoril. Nüüd pannakse see enne minimeerimist oma kohale.
- **Viidud või peidetud:** maksimeeritud aken, mis viidi teisele monitorile klahvidega Win + Shift + nool, avaneb järgmisel korral seal, ja kella kõrvale peidetud aken hoiab oma viimast kohta.
- **Testid:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Parandatud – Mänguaega arvestatakse üks kord
- **Pärast peatamist või pausi:** käitust ei liideta enam tundidele, mida Steam on juba värskendanud. Varem peeti selliseid mänge lõpetatuks ja jäeti järgmisel käivitamisel välja, kuni programm taaskäivitati.
- **Testid:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Muudetud – Korrastatud uus aken suumiga
- **Igal tööl on oma menüükirje:** *Mänguaeg*, *Saavutused* ja *Tasuta paketid* on nüüd kõrvuti, jaotatuna jaotistesse *Idlemine*, *Mängud* ja *Tulemused*. Menüü näitab oma nimesid ja seda, mitu mängu käib.
- **Lüliti on lüliti:** klõps valikul *Saavutused* ei jäta enam vana mänguaja loendit seisma, kui programmil on tegemist. Otsinguväljad on jälle oma veergude kohal.
- **Suum:** tehke loendeid suuremaks või väiksemaks nuppudega otsingu kõrval, Ctrl + hiirerattaga või klahvidega Ctrl + ja Ctrl − (70–250%). Suurendada saab ka kogu akent (80–200%, pärast taaskäivitust).
- **Sätted nagu Windowsis:** kokkuvõtlikud, keskel ja viieks alaks jaotatud, mitte üle kogu ekraani venitatud. Värskendustel on oma leht.
- **Testid:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Uus – Reanumbrid igas mänguloendis
- **Arvud kõige vasakul:** mänguaja ja saavutuste loendid loevad nüüd oma ridu, nagu tasuta paketid juba tegid: lihtsad arvud, mis näitavad kerides, millist kohta loendis te vaatate. Pärast iga uut järjekorda, vahekaarti või otsingut algavad need jälle 1-st.
- **Ainult juhis:** arvud ei järjesta midagi; järjekord tuleb endiselt menüüst. Klõps märgil „#“ ei muuda midagi ja selle kohal tasuta pakettides olnud otsinguväli, millest polnud kasu, on kadunud.
- **Välja lülitatav:** uus valik mõlema akna sätetes, salvestatud kui `row_numbers` failis `config.json`.
- **Testid:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

- **Testid:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Parandatud – Uus aken on sujuv ja näitab oma loendeid
- **Filtrid näitavad jälle oma mänge:** *Tegemata*, *Valmis* ja teised filtrid saavutustes jäid klõpsates tühjaks. Tasuta pakettidel, salvestusruumi halduril ja turul oli sama viga. Vahetus võtab nüüd mõne sajandiksekundi.
- **Kerimine uuesti ehitatud:** üks liug, mis järgneb rattale kohe ega kesta kunagi kauem, kui programmil on tegemist. Libisevad ka puuteplaadid ja vabalt pöörlevad rattad. Read joonistatakse üks kord ja siis ainult liigutatakse.
- **Pildid on kohal enne teid:** kogu teegi salvestatud pildid loetakse pärast käivitamist mällu. Puuduvad tuuakse vaikselt Steamist.
- **Mänguaeg ja saavutused vahetuvad kohe** ja Steami aeglane vastus pärast ebaõnnestunud mängu ei pea enam akent kinni.
- **Seatav:** libisemise tunnetus, joonistatud read, ette lugemine, ette toomine ja piltide mälu (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` failis `config.json`).
- **Testid:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Parandatud – Väikesed aknad
- **Uus aken:** kitsas aknas jätkuvad nupuread teisel real, filtripaneel voldib end kokku ja mängunimed jäävad loetavaks, mitte ei kahane kolme täheni.
- **Klassikaline aken:** olekurida all ja SteamDB impordi nupud olid pildist välja surutud ja on jälle näha. Nupuread jätkuvad teisel real ja tasuta pakettide filtrid voldivad madalas aknas ühele reale (klõps pealkirjal avab need).
- **Käsurida ja server:** muudetud pere- ja sihisätteid märgatakse ka siis, kui teek laadib.
- **Testid:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Muudetud – Uus aken (Qt)
- **Sujuv ja nüüdisaegne:** programm avaneb uue aknaga. Loendid kerivad sujuvalt ja peatuvad tervetel ridadel ning see näeb Windowsis, macOS-is ja Linuxis välja ühesugune. Iga leht ja iga valik on üle kolinud.
- **Kujundused ja jooksev valgus:** valmis kujundused või teie enda värvid ja värviline valgus, mis jookseb ümber akna, kaartide või tabeli. Kõik on seatav ja välja lülitatav.
- **Graafika ülekatet pole:** aken joonistab ilma Direct3D ja OpenGL-ita, nii et MSI Afterburner ja RivaTuner jäävad sellest eemale.
- **Klassikaline aken jääb esialgu alles:** nupp all vasakul taaskäivitab programmi sellega, nupp selle sätetes viib tagasi uude aknasse (Qt). Käivad mängud käivad edasi.
- **Hea teada:** allalaadimine on suurem, sest Qt tuleb kaasa. Kus uus aken ei avane (näiteks macOS-is enne versiooni 14), avaneb klassikaline ise.
- **Parandatud – pärast pausi:** kui programm oli pausil, sest te mängisite, kasutusel oli teine seade või ajakava ütles nii, lõppesid pausil mängud kohe pärast taaskäivitust uuesti ja langesid käitusest välja. Nüüd jätkavad need.
- **Testid:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Parandatud – Taaskäivitus pärast värskendust
- **Akent saab kohe kasutada:** poe kataloogi ja hinnaloendit loetakse taustal. Varem võis programm pärast käivitamist umbes kümme sekundit näidata, et see ei vasta.
- **Käivaid mänge ei näidata enam peatatuna:** kuni uus versioon pole neid üle võtnud, ütleb see, et neid võetakse üle. *Käivita* jääb seniks lukku, nii et ükski mäng ei käi kaks korda.
- **Õige monitor:** maksimeeritud aken avaneb monitoril, kus see oli, mitte põhimonitoril.
- **Testid:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Lisatud – Käsurida ja serverirežiim
- **Tippimine klõpsamise asemel:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` ja muud juhivad käivat programmi, koos valikuga `--json` ja väljumiskoodidega skriptide jaoks.
- **Serverirežiim:** `steam-idle serve` käib täiesti aknata, samade sätete, ajakavade, pauside, telefoni kaugjuhtimise ja AI ligipääsuga. See ootab Steami, teeb pausi, kui Steam on kadunud, ja peatub korralikult.
- **Dockeri tõmmis:** `ghcr.io/rheinwolf/steam-idle-automation:server` Steami ja sisselogimiseks mõeldud brauseriaknaga. Sisse logite ise. Sisselogimist ja idlemist konteineris pole veel päris kontoga proovitud.
- **Seatav:** uus sätete rühm *Käsurida ja serverirežiim* (`cli_*`, `server_*` failis `config.json`). Saavutused vajavad iga kord valikut `--yes`.
- **Testid:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Parandatud – Hiireratas keris kaht akent korraga
- **Kerib ainult hiire all olev aken:** kui vahekaart *Sätted* oli lahti, keris hiireratas teises aknas (salvestused, saavutused, loendid, mis tahes dialoog) ka selle taga olevat sätete lehte. Sätete leht kuulas kogu programmi iga rattasündmust. Nüüd kerib see ainult siis, kui hiir on lehe enda kohal; lehe sees olev tekstiväli või loend, mida saab veel kerida, hoiab ratta endale ning ripploend või arvuväli ei liiguta enam lehte, kui selle väärtus muutub.
- **Testid:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Parandatud – Aken hangus nupul „Otsi värskendusi“
- **Enam ei hangu:** kui Windows ei lase programmil oma kausta kirjutada (tavaliselt kõigile kasutajatele tehtud install kaustas Program Files), hangutas *Otsi värskendusi* – ja automaatne kontroll iga 6 tunni järel – kogu akna, niipea kui leiti uus versioon. Idletavad mängud käisid taustal edasi, kuni programm suleti. Põhjus oli sisseehitatud värskendaja kirjutuskatse: Windows vastab, et juurdepääs on keelatud, ja Pythoni ajutiste failide funktsioon loeb seda nii, et nimi on võetud, ning proovib järgmist nime – kuni umbes kaks miljardit korda. Nüüd kirjutab katse ühe lihtsa proovifaili ja vastab kohe.
- **Tähtis versioonidele 1.3.8–1.4.3:** installige 1.4.4 üks kord väljalaske lehe failiga `…-Windows-Setup.exe`; vana versiooni värskendusaken hanguks uuesti.
- **Testid:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Lisatud – Programm räägib 17 keelt
- **15 uut keelt:** prantsuse, hispaania, itaalia, portugali (Brasiilia), hollandi, poola, vene, ukraina, türgi, jaapani, hiina (lihtsustatud), hiina (traditsiooniline), korea, araabia ja hindi liituvad inglise ja saksa keelega – kõik programmi umbes 1530 teksti, samade kohatäitjatega (test kontrollib igaüht).
- **Järgib süsteemi keelt:** *Sätted → Keel* algab automaatse valikuga, mis järgib süsteemi (soovitatav). Programm kasutab siis Windowsi kuvakeelt (macOS-is/Linuxis süsteemi lokaati) ja läheb üle inglise keelele, kui see keel pole üks 17-st. Iga keele saab valida ka käsitsi; `config.json` hoiab seda väljal `language` (tühi = automaatne). Muudatus kehtib pärast taaskäivitust ja programm ütleb seda.
- **Arvud ja Steami tekstid klapivad:** keeled, mis kirjutavad 1,5, saavad kümnendkoma ning Steami lehti ja saavutuste nimesid küsitakse valitud keeles (hindi kasutab inglise keelt, sest Steamil hindi keelt pole).
- Araabia keelt näidatakse vasakult paremale, sest Tkinteril pole paremalt vasakule paigutust. Flutteri programm räägib endiselt inglise ja saksa keelt.
- **Testid:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Üksikuid muudatusi pole – vaadake [ühist muudatuste logi](CHANGELOG.md).
- **Testid:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Lisatud – Kogu Steami kataloog vahemällu, vahemälud oma kaustas
- **Kogu Steami kataloog (valikuline, vaikimisi väljas):** *Sätted → Hoia vahemälus kogu Steami kataloogi* laadib **iga Steami rakenduse** loendi ja saavutuste arvud (Web API võti + SteamID64) ning teeb Steami profiili kontrolli („Steam is learning about this game“) igale saavutustega mängule – enne teie enda mängudele. Uus mäng on siis saabudes juba tuntud. Salvestatud, järjestatud 0 kuni ∞, failis `steam_catalog.json`.
- **Värskendage või ehitage uuesti:** *Värskenda kataloogi* küsib ainult uusi ja muutunud rakendusi (ka automaatselt kord päevas); *Ehita kataloog uuesti …* kustutab pärast küsimust failid `steam_catalog.json` ja `profile_features_cache.json` ning alustab nullist. Esimene täielik profiili kontroll võtab taustal umbes kaks päeva (üks poeleht iga 2,5 sekundi järel), pärast seda lisatakse ainult uusi mänge.
- **Tasuta paketid** kasutab kataloogi saavutuste arve ega küsi neid enam Steamilt.
- **Vahemälu kaust:** iga vahemälu elab nüüd oma kaustas, sätetest ja edenemisest eraldi – vaikimisi `<data folder>\cache`, sätetes saab valida iga teise kausta. Olemasolevad vahemälud kolivad sinna üks kord, midagi ei kirjutata üle ega laadita uuesti; rakenduse värskendused ei puuduta neid kunagi. Mõlemad programmid kasutavad sama kausta (`config.json` võti `cache_dir`).
- **Testid:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Lisatud – Natiivsed Windows ARM64 allalaadimised
- **Windows ARM64:** uued allalaadimised ARM-sülearvutitele (nt Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Aken käib natiivse ARM64 koodina, mitte Windowsi x64 emulatsioonis.
- **Steami osa jääb x64-ks:** Valve pakub Steami teeki (`steam_api64.dll`) ainult x64 jaoks ja ARM64 programm ei saa seda laadida. Nii jääb iga mängu väike tööprotsess x64-ks ja käib Windowsi emulatsioonis, täpselt nagu Steam ise ARM-sülearvutites. See on ARM64 allalaadimises kaasas failina `steam_worker_x64.exe`.
- **Värskendused jäävad ARM64-ks:** ARM64 versioon värskendab ainult ARM64 failidele, x64 versioon ei vali neid kunagi.
- **Testid:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI ehitab mõlemad programmid päris Windows ARM64 masinas

## [1.1.7] – 2026-12-20

### Muudetud – Iga JSON-fail on loetav ja järjestatud
- **Järjestatud A-st Z-ni, 0-st lõpmatuseni:** iga andmefail, mille programm kirjutab (sätted, lõpetatud mängude loendid, Steami profiili kontroll, poe vahemälud, hinnad …), loetleb oma kirjed nüüd lugemise järjekorras: nimed tähestiku, AppID-d väärtuse järgi (9 enne 10 enne 100). Äsja kontrollitud mäng pannakse oma kohale, mitte ei lisata lõppu.
- **Kõikjal loetav:** kõik JSON-failid kasutavad nüüd loetavat paigutust, üks kirje rea kohta, ükski pole enam üks lõputu rida. Logifail jääb selliseks, nagu see on.
- **Tähendusega järjekord jääb:** loendid, mille järjekord loeb (kollektsioonireeglid, otsingu järjekord, ajajooned), hoiavad seda. AppID-de loendid (välistusloend, lisa-AppID-d, pausi erandid) salvestatakse järjestatult.
- **Mõlemas rakenduses sama:** Python ja Flutter kirjutavad täpselt sama faili. Olemasolevad failid järjestatakse järgmisel salvestamisel.
- **Testid:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` laiendatud

## [1.1.6] – 2026-12-20

### Lisatud – Igal väljalaskel on pakett
- **Paketid igale väljalaskele:** töövoog *Record a deployment* kontrollib nüüd ka seda, kas versioonil on lehel ghcr.io oma pakett. Kui see puudub, ehitab see paketi üks kord selle versiooni märgendist ja avaldab selle. Puudus ainult 0.0.3; kõigil teistel väljalasetel oli see juba olemas.
- **Juurutused igale väljalaskele:** kõik 111 väljalaset, 0.0.3-st 1.1.4-ni, on nüüd kirjas GitHubi juurutustena, mis viivad oma väljalaske lehele.
- **Testid:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Muudetud – Windowsi .exe-failid ei näe Microsoft Defenderile enam välja nagu pahavara
- **Oma alglaadur:** Microsoft Defenderi masinõpe nimetas v1.1.4 kaasaskantavat versiooni troojalaseks – valehäire. Põhjus on PyInstalleri valmis alglaadur (väike lahtipakkija .exe alguses), mida tuhanded pahavara näidised jagavad baidi täpsusega. Iga väljalase kompileerib nüüd oma alglaaduri lähtekoodist ja kontroll peatab väljalaske, kui valmis alglaadur tagasi hiilib.
- **Faili üksikasjad:** iga Windowsi .exe nimetab nüüd oma avaldaja (Rheinwolf), toote, versiooni ja autoriõiguse (paremklõps → *Properties* → *Details*).
- **KKK:** mida teha, kui Defender või mõni teine viirusetõrje programmist teatab.
- **Testid:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Lisatud – Täielik teekaart, igast väljalaskest saab juurutus
- **Teekaart jälle täielik:** README teekaart (inglise keeles ja kõigis 16 tõlkes) loetleb jälle iga ilmunud versiooni, 0.0.2-st 1.1.4-ni. Uus test hoolitseb selle eest, et ükski versioon ei ilmuks ilma oma teekaardireata.
- **Juurutused:** iga lõpetatud väljalase pannakse nüüd kirja GitHubi juurutusena (keskkond *release*), mis viib selle väljalaske lehele – alles siis, kui kõik failid on üles laaditud. Vanemaid versioone saab kirja panna uue töövooga *Record a deployment*.
- **Testid:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Lisatud – Steami profiili kontroll: sätetes selgitatud + alusta uuesti
- **Sätted näitavad kontrolli:** valiku *Nagu Steami profiilis* all ütleb reaalajas rida, kui kaugel see on (nt *kontrollitud mänge 1514 / 2600 – käib, jäänud kõige rohkem umbes 45 min*; lõpus: mitu loeb, mitu Steam välja jätab, mitmel pole poelehte), koos lihtsa selgitusega, miks arv algab hinnanguna ja muutub mäng-mängult täpseks.
- **Alusta kontrolli uuesti …** (küsib enne) kustutab faili `profile_features_cache.json` täielikult, koos varukoopiaga, ja kontrollib iga mängu uuesti – juhuks, kui arv paistab vale või kontroll peatus vigadega. Veel käiv kontroll peatub ega saa vana faili tagasi kirjutada.
- **Parandatud – Steami profiili arv liiga suur:** otseteed „üle 100 saavutuse“ ja „Steami kogumiskaardid“ lugesid tähenduseks „loeb profiilil“ – vanemate mängude puhul vale („18+“: 5000 saavutust, „Deuterium Wars“: kaardid, Steam jätab mõlemad välja). Nüüd loetakse iga mängu poelehte; vanad vahemälud unustavad oma vastused „loeb“ üks kord ja kontrollivad need uuesti.
- **Testid:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Lisatud – Jätkab kella kõrval + akna mälu
- **Mida X teeb:** *Sätted → Lisad → Akna nupp X*: küsi iga kord, jätka kella kõrval või välju. Küsimuses on märkeruut *Jäta minu valik meelde*.
- **Ikoon kella kõrval (teavitusala):** vasakklõps = väike ülevaade rakenduse värvides (mänguaeg, saavutused, tasuta paketid koos oleku, edenemisriba, arvude ja järelejäänud ajaga), topeltklõps = ava aken, paremklõps = menüü olekuga, *Ava aken*, mänguaja ja saavutuste käivitamine/peatamine ning *Välju*. Kohtspikker näitab üherealist kokkuvõtet. Valikuline: ka minimeerimisnupp peidab sinna. Räägib Windowsiga otse, lisapakette pole.
- **Akna mälu:** monitor, asukoht, suurus ja maksimeeritud/täisekraan (**F11**) tulevad järgmisel käivitamisel tagasi. Kui seda monitori enam pole, avaneb aken põhimonitoril, mitte väljaspool ekraani.
- **Automaatkäivitus *minimeeritult*** läheb kella kõrvale, kui ikoon on kasutusel.
- **Testid:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Parandatud – *Ühenda Claude Desktop* uuemate Claude Desktopi versioonidega
- **Jälle õige fail:** uuemad Claude Desktopi versioonid kolisid oma andmed kausta `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Nupp kirjutas ikka veel vanasse kausta, kuhu on jäänud ainult kolimismärge, nii et Claude ei näinud programmi kunagi. Nüüd leiab see uue kausta (otse või märkme kaudu) ja kirjutab sinna; kui Claude on kolinud, jäetakse vanad kaustad rahule.
- **„Ühendatud“ räägib tõtt:** vana kirje kaustas, mida Claude enam ei loe, ei loe enam ühendatuks.
- 🔒 Endiselt ainult failid nimega `claude_desktop_config.json`, kaustas `Claude` või otse kausta `Claude-Data` sees olevas kaustas `claude_<id>`. Märkmest võetakse ainult kausta nimi, mitte kunagi tee.
- **Testid:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Lisatud – AI-abilised (MCP)
- **AI-abilised (MCP):** programm räägib **MCP-d** (Model Context Protocol), avatud standardit, mida mõistavad Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio ja paljud teised. Üks liides iga AI jaoks – ükski neist ei vaja oma.
- *Sätted → AI-abilised (MCP) → Luba AI-abilised.* Klõpsake **Ühenda Claude Desktop** – või **Teised AI-rakendused…**, valige oma rakendus ja kopeerige näidatud tekst.
- **Alati (ainult lugemine):** kõigi kolme režiimi olek järelejäänud ajaga · suurte loendite (tuhanded mängud) otsing nime, oleku, edenemise, tundide või avamata saavutuste järgi · loendi statistika · ühe mängu leidmine kõikjalt · logi (saladused filtreeritud) · sündmused (käitus lõppes, siht täis, pakette lisati) · see juhend 17 keeles.
- **Ainult valikuga *Luba juhtimine*:** mänguaja, saavutuste ja tasuta pakettide käivitamine/peatamine · teegi uuesti laadimine · mänge korraga · ühe mängu käivitamine/peatamine. Saavutused vajavad lisaks teie *Jah*-sõna vestluses: AI peab enne küsima.
- 🔒 Kuulab **ainult aadressil 127.0.0.1** – miski teie võrgus ega internetis selleni ei ulatu. Vajab **oma võtit** (mitte telefoni koodi). 10 valet võtit lukustavad selle minutiks. Ei anna kunagi välja Steami Web API võtit, sisselogimisküpsiseid, telefoni koodi ega selle saladust. Logiread on filtreeritud.
- **Testid:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Lisatud – Saavutuste arv nagu Steami profiilis
- **Kaks arvu, kumbagi saab sisse või välja lülitada:** *Kogu teek* liidab kokku iga teie mängu kõik saavutused (nagu varem). *Nagu Steami profiilis* jätab välja mängud, mille poeleht ütleb „Steam is learning about this game“ – Steam ei arvesta neid profiili saavutuste ja lõpetatud mängude arvudes, mistõttu profiil näitas vähem. Mõlemad lülitid on sätetes *loomuliku avamise* kõrval; *Miks kaks arvu?* selgitab seda üksikasjalikult.
- **Kuidas rakendus seda teada saab:** üle 100 saavutuse või Steami kogumiskaardid loevad alati; muidu loetakse poelehte üks kord (üks leht iga 2 sekundi järel, nii et Steam kunagi ei blokeeri) ja jäetakse meelde failis `profile_features_cache.json` (mõlema programmi ühine).
- **Testid:** 9 uut testi (`test_profile_features.py`), 579 kokku.

## [1.0.8] – 2026-12-20

### Lisatud – Kombineeritud siht: tasulised mängud hinna, kõik muu mänguaja järgi
- **Uus sihirežiim *Kombineeritud*:** hinnaga mängud idlevad kuni oma tunnihinna eesmärgini (näiteks 0.00 €/h), tasuta mängud, tasuta litsentsid, rakendused, tööriistad ja hinnata mängud aga kindla sihtmänguajani – mõlemad ühes käituses.
- **Turvaline algus:** kuni hinnad veel laadivad, ei käivitu midagi; sihtmänguajaga 0 idletakse ainult hinnaga mänge.
- **Muutke sihti käituse ajal:** vahetus kindla mänguaja, lõputu, tunnihinna ja kombineeritud sihi vahel (või tundide või €/h eesmärgi muutmine) küsib mänguaja käimise ajal nüüd enne. Pärast jah-sõna ehitatakse järjekord uuesti ja käivad mängud, mille järelejäänud aeg muutub, taaskäivituvad kohe uue ajaga – juba käidud aeg loeb.
- **Testid:** 6 uut testi (`test_price_target.py`, `test_live_retarget.py`), 570 kokku.

## [1.0.7] – 2026-12-20

### Lisatud – Kõigi kolme režiimi lõpuaeg kokku
- **Üks lõpuaeg kõigele:** uus riba *Lõpuni kokku (kõik režiimid)* ülevaate ülaosas ütleb, kui kaua läheb, kuni tasuta paketid on kõik lunastanud, iga saavutus on avatud ja iga mäng on oma sihttunnid täitnud. Režiimid käivad kõrvuti, nii et see pole kolme aja summa, vaid hetk, mil lõpetab kõige aeglasem režiim – *pudelikael*, mis on nimetatud kohe kuupäeva kõrval.
- **Meelega paralleelselt:** lunastatud mängud saabuvad tasuta pakettide mõõdetud kiirusega, saavutustega mäng avatakse enne ja idletakse pärast, saavutused ja mänguaeg hoiavad oma piiranguid ja jagavad Steami 32 kohta. Teie päevarütm teeb käimisajast päris kuupäeva. Kui midagi ei käi, näitab see ette teie märgitud tasuta pakettide samme. Samm-sammulise arvutuse nägemiseks viige hiir selle kohale.
- **Testid:** 13 uut testi (`test_total_eta.py`, Flutteri programmiga ühist juhtumit), 564 kokku.

## [1.0.6] – 2026-12-20

### Muudetud – Sätete leht kasutab suurte ekraanide laiust
- **Kuni kolm veergu:** laias aknas (alates umbes 2100 px, nt 32" ekraan täisekraanis) näitab vahekaart *Sätted* oma rühmi kolmes veerus, alates umbes 1300 px kahes, sellest väiksemas ühes nagu varem. See, milline rühm millises veerus on, on paigas, nii et midagi ei hüppa.
- **Read murduvad, mitte ei lõigata neid ära:** nuppude ja väljade read, mis kitsamasse veergu enam ei mahu, jätkuvad järgmisel real ja pikad vihjetekstid murduvad veeru laiuse järgi.
- **Testid:** 3 uut testi (`test_settings_layout.py`), 551 kokku.

## [1.0.5] – 2026-12-19

### Parandatud – „seanss aegunud“, kuigi te olite sisse logitud
- **Enam pole valet teadet „seanss aegunud“:** pärast umbes 30 lunastamist mõne minuti jooksul vastas Steam järgmistele, saates need oma sisselogimislehele – kuigi sisselogimine ise oli korras (kontroll ütles iga kord *sisse logitud*). Rakendus pidas seda aegunud seansiks, uuendas seda ikka ja jälle ning küsis lõpuks uusi küpsiseid. Nüüd kontrollib see sisselogimist: sisse logitud, aga saadetud sisselogimislehele = Steami aktiveerimiste piirang, nii et algab tavaline puhkeaeg ja seanss jäetakse rahule.

### Muudetud – Tasuta paketid ainult lunastab pakette
- **Automaatset töövoogu enam pole:** *Käivita* tasuta pakettides nüüd ainult lunastab pakette – puhkeajaga ja, kui see on sisse lülitatud, lõputu tsükliga, mis toob pärast puhkeaega järgmised paketid. Teegi uuesti laadimise, saavutuste avamise ja mänguaja idlemise lülitid on kadunud: saavutused ja mänguaeg käivitatakse nende enda vahekaartidel ja tasuta paketid ei võta neid enam üle. Vanad sätted lülitatakse automaatselt välja.
- **Testid:** 7 uut testi (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 kokku.

## [1.0.4] – 2026-12-19

### Parandatud – Iga väljalase sisaldab täpselt oma versiooni
- **Väljalase ehitab õige commiti:** iga väljalaske ehitusülesanne võtab nüüd täpselt selle commiti, mis selle käivitas. Varem võttis ülesanne selle, millele `main` käivitumise hetkel osutas, nii et ehituse ajal ühendatud pull request võis sattuda eelmise versiooninumbri alla või jäi mõni versioon vahele (v1.0.0 jäi nii ilma allalaadimisteta).
- **Testid:** 3 uut testi (`test_release_workflow.py`), 541 kokku.

## [1.0.3] – 2026-12-19

### Parandatud – paketid lisatakse loendis näidatud järjekorras
- **Nähtav ülaosa võetakse enne:** kui poeotsing algas uusimatest ja loend oli järjestatud saavutuste järgi, võeti uusimad nimetused (sageli teadmata saavutuste arvuga, seega kaugel loendi all), samal ajal kui loendi ülaosa ei liikunud kunagi. Nüüd võetakse pakette täpselt loendis näidatud järjekorras: kõige ülemist kontrollitakse, see lisatakse ja lahkub loendist *Tegemata*, siis liigub järgmine üles.
- **Testid:** 3 uut testi (`test_claim_follows_view.py`), 538 kokku.

## [1.0.2] – 2026-12-19

### Parandatud – Krahhikindel salvestamine, mõlemad programmid korraga
- **Enam pole kaotatud ega poolikult kirjutatud faile:** iga andmefail (sätted, lõpetatud mängud, tasuta pakettide ajalugu, vahemälud, telefoni kaugjuhtimise sertifikaat …) kirjutatakse kordumatu nimega ajutisse faili, kontrollitakse ja alles siis vahetatakse sisse. Krahh, voolukatkestus või täis ketas jätab alles eelmise versiooni.
- **Automaatne parandus:** viimane korras versioon jääb alles kujul `<file>.bak`. Kahjustatud fail taastatakse käivitamisel sellest, kahjustatud hoitakse alles kujul `<file>.corrupt` ja programm teatab teile.
- **Python ja Flutter samal ajal:** salvestamine kirjutab ainult teie muudetud sätted ja hoiab alles selle, mida teine programm vahepeal muutis (sama säte: kehtib hilisem salvestus); lõpetatud mängude loendid liidetakse.
- **Ebaõnnestunud salvestused on näha:** täis ketas või puuduv kirjutusõigus annab nüüd selge teate, mitte ei ebaõnnestu vaikselt.
- **Rohkem saladusi logis peidus:** varjatud on ka telefoni kaugjuhtimise token ja sidumiskood ning IsThereAnyDeali võti.
- **Väljalase ainult roheliste testidega:** väljalase ehitatakse alles siis, kui kõik Pythoni ja Flutteri testid on läbitud.
- **Dokumendid:** README sissejuhatus, banner ja pealkirjad parandatud kõigis 17 keeles; viki leht *Andmed ja privaatsus* selgitab turvalist salvestamist.
- **Testid:** 35 uut testi (turvaline salvestamine, sätete ühilduvus Flutteri programmiga ühiste testandmete abil, kasutajaliidese tekstid, Setupi AppId-d), 535 kokku.

## [1.0.1] – 2026-12-19

### Muudetud – Design Alpha: kopeeritud failide loend keerleva märgi asemel
- **Design Alpha Setup – failide loend reaalajas:** installimise lehel näitab Design Alpha Setup nüüd iga äsja kopeeritud faili kaasa kerivas loendis koos loenduriga (*kopeeritud faile: 123*). Tiirlevat komeeti enam pole. Tavaline Setup on sama.
- **Testid:** Setupi testid uuendatud, 500 kokku.

## [1.0.0] – 2026-12-19

### Parandatud – Varajast juurdepääsu ei tuntud ära, vale puhkeaeg
- **Varajane juurdepääs tuntakse nüüd ära:** 0.9.8 kirjutas Idle Medieval Taverni kohta ikka, et tasuta SubID-d pole. Põhjus: igal Steami poelehel on stiilireegel, mis mainib ostukasti, isegi kui lehel ostukasti üldse pole, ja kontroll pidas seda ostukastiks. Nüüd loeb ainult päris ostukast, nii et loend ütleb *Varajane juurdepääs ilma ostuvõimaluseta – uutele mängijatele enam ei müüda*. Kui `/api/appdetails` ei tea rakendusest midagi (müügilt eemaldatud mängud), loetakse ka poelehte ennast, mitte ei öelda, et teie konto jaoks poelehte pole.
- **Suletud mängutestid:** Gridironi, NightSpawni ja sarnaste lehed pakuvad ainult nuppu *Request access* – loend ütleb nüüd *suletud mängutest – ainult poelehe nupu „Request access“ kaudu*.
- **Piirangu üle otsustab Steam, mitte meie loendur:** oma loendur (umbes 30 iga 90 minuti kohta) ainult oletab Steami piirangut; käsitsi lisamised ja teine rakendus võivad selle ette ajada (see näitas 32/30, kuigi käsitsi lisamine veel töötas). Kui see ütleb, et on täis, proovitakse järgmist paketti ikkagi: kui Steam selle vastu võtab, otsustab sealtpeale Steam, kuni see ise piirangust teatab; alles siis algab puhkeaeg.
- **Testid:** 8 uut testi (`test_store_page_reason_real.py`), 500 kokku.

## [0.9.9] – 2026-12-19

### Muudetud – Nutikam Setup, valikuline uus välimus
- **Käiv programm suletakse enne:** enne installimist kontrollib Windowsi Setup, kas programm käib selle installikaustast, ja küsib, kas see sulgeda. Enne suletakse see leebelt (nagu X-i klõpsates, nii et idlemine peatub korralikult) ja kindla käega, kui see 6 sekundi pärast veel käib. Mujal olevad kaasaskantavad koopiad käivad edasi.
- **Töölaua otsetee värskendamisel:** värskendus näitab nüüd märkeruutu *Jäta töölaua otsetee alles*, mis on märgitud, kui otsetee on teie töölaual. Eemaldage linnuke ja otsetee eemaldatakse. Ühine Setup teeb sama mõlema programmiga.
- **Design Alpha:** lisa-Setup `…-Setup-Design-Alpha.exe` uues tumedas ilmes (taustapilt, tervitusleht, sujuv ilmumine, animatsioon installimise ajal). See installib täpselt sama programmi.
- **Testid:** 5 uut Setupi testi (`test_combo_installer.py`), 492 kokku; Windowsi proovikäik kontrollib nüüd ka sulgemist ja otseteed.

## [0.9.8] – 2026-12-19

### Muudetud – Selge põhjus iga tasuta litsentsita nimetuse juures
- **Selged põhjused, mitte „tasuta SubID-d pole“:** kui poelehel pole midagi lisada, ütleb loend nüüd, miks: *maksab raha (17,49€, -75%)* mängudel, mis on ainult soodushinnaga või tasuta nädalavahetusel, *Varajane juurdepääs ilma ostuvõimaluseta – uutele mängijatele enam ei müüda*, *müügilt eemaldatud*, *pole veel ilmunud (peagi tulekul)*, *tasuta mängitav ainult Steami kliendi kaudu* või *poelehel pole ostuvõimalust – eemaldatud või teie piirkonnas ei müüda*. Tasulised nimetused lähevad rühma *Maksab raha* ja neid kontrollitakse nädala pärast uuesti. Varem vahele jäetud kirjed hoiavad oma vana teksti, kuni kasutate nuppu *Proovi vahele jäetuid uuesti*.
- **Testid:** 10 uut testi (`test_no_free_sub_reason.py`), 487 kokku.

## [0.9.7] – 2026-12-19

### Parandatud – Loendurid otsingu ajal, aknad õigel monitoril
- **Loendurid, kuni otsing käib:** *Laaditud / kokku* näitab Steami koguarvu märgiga *~*, kuni kõik lehed on laaditud (Steam ainult hindab seda), ja *tegemata* loeb ainult juba laaditud nimetusi – sama arv nagu vahekaardil *Tegemata*, nt *tegemata 10 530 · ~13 104 pole veel laaditud*. Varem loeti ka laadimata nimetused tegemata hulka (23 634, mitte 10 530). Edenemisrida on *Laaditud: 11 600 / ~24 704*.
- **Aknad avanevad õigel monitoril:** lisaaknad (uuesti laadimise dialoog, ajalugu, litsentside koristamine …) ja teatekastid avanevad programmi akna kohal keskel, samal monitoril. Varem pani Windows need põhimonitoril üles vasakule – kui programm oli teisel monitoril täisekraanis, nägi see välja nagu krahh.
- **Testid:** 8 uut testi (`test_dialog_place_and_counts.py`), 477 kokku.

## [0.9.6] – 2026-12-19

### Muudetud – Kaitstud saavutuste uus proovimine
- **Uuesti proovimise nupp kolis:** kaitstute uuesti proovimine ei ole enam saavutuste vahekaartide vahel nagu veel üks vahekaart. See ilmub ainult kontrollitud ja kaitstud mängude vahekaardil, eraldi ja arvuta: *🔁 Proovi uuesti ▾* avab menüü kirjega *Kõik kaitstud mängud (n)*. Üksik mäng läheb tagasi olekusse *Avamata* paremklõpsuga › *🔁 Proovi seda kaitstud mängu uuesti*.
- **Testid:** 4 uut testi (`test_retry_protected_menu.py`), 469 kokku.

## [0.9.5] – 2026-12-19

### Muudetud – Tasuta pakettide vahemälu on loetav
- **Loetavad vahemälu failid:** `free_cache.json` (tasuta pakettide otsing) ja `appdetails_cache.json` (hinnad, põhimängud) salvestatakse nüüd korraliku loendina: taandega, üks kirje rea kohta, mitte ühe lõputu reana. Saate need avada igas tekstiredaktoris ja alla kerida. Olemasolevad failid muutuvad loetavaks järgmisel salvestamisel (mis tahes otsing või *🔄 Laadi uuesti*). Programm loeb mõlemat paigutust.
- **Testid:** 3 uut testi (`test_readable_json.py`), 465 kokku.

## [0.9.4] – 2026-12-19

### Lisatud – Kaitstud saavutuste uus proovimine, tasuta pakettide päris uuesti laadimine, rea esiletõst
- **Kaitstute uuesti proovimine:** saavutuste vahekaartidel on uus nupp *🔁 Proovi kaitstuid uuesti (n)*, nagu *Proovi vahele jäetuid uuesti* tasuta pakettides. See saadab iga kontrollitud ja kaitstud mängu tagasi olekusse *Avamata* ja järgmine saavutuste käitus kontrollib seda uuesti Steami praeguse loendi järgi. Saavutusi, mille Steam märgib kaitstuks (ainult serveris), ei saa endiselt avada ükski tööriist – uus proovimine aitab, kui mängu värskendati või varem midagi ebaõnnestus.
- **🔄 Laadi uuesti alustab tõesti nullist:** lühike dialoog küsib, mida pühkida: otsingu vahemälu (loend, koguarv, saavutuste arvud), rakenduse üksikasjade vahemälu (hinnad, põhimängud), automaatsed vahelejätmised (maksab raha, põhimäng puudub, tasuta paketti pole …) ja soovi korral teie enda käsitsi vahelejätmised. Valik jäetakse meelde. Juba lisatud nimetused jäävad alati. Loendurid algavad 0-st ja kasvavad uuesti, kuni kogu pood läbi otsitakse. *⚡ Laadi KÕIK* seevastu hoiab kõik alles ja ainult jätkab sealt, kus viimane otsing pooleli jäi.
- **Rea esiletõst kaob:** klõps mis tahes kohas väljaspool loendit (selle kohal, nupul, teises loendis) või loendi tühjal osal eemaldab nüüd esile tõstetud rea. Kirje valimine paremklõpsu menüüst hoiab selle alles.
- **Värskenduse vead on jälle näha:** kui värskenduse allalaadimine ebaõnnestus, näitab aken nüüd Steam Idle Automationi veateadet, mitte ei tee vaikselt krahhi.
- **Testid:** 12 uut testi (`test_retry_protected_reload.py`), 462 kokku.

## [0.9.3] – 2026-12-19

### Parandatud – Tasuta paketid: tasuta põhimängud, tasulised mängud, uuesti proovimise nupp
- **Tasuta põhimäng enne:** kui DLC vajab põhimängu, mis on ise tasuta (tasuta mängitav või -100% kingitus), lisab programm enne põhimängu ja siis DLC, mitte ei jäta DLC-d igaveseks vahele. Mõnda tasuta mängitavat mängu (nt *Simutrans*) saab lisada ainult Steami kliendis – siis ütleb DLC seda ja paremklõps › *Lisa põhimäng Steamis (klient)* avab Steami installiakna (lihtsalt sulgege see, mäng jääb teie teeki).
- **Vahele jäetud tulevad ise tagasi:** põhimängu ootavad DLC-d lähevad tagasi loendisse *Tegemata*, niipea kui põhimäng on teil olemas.
- **Tasulisi mänge enam ei proovita:** Steami tasuta otsing loetleb ka tasuta nädalavahetusel või prooviajal olevaid mänge (nt *Battlefield 6* hinnaga 17,49 €). Need jäetakse nüüd vahele põhjusega *Maksab raha*, enne kui programm litsentsi üldse otsib.
- **Uuesti proovimise nupp parandatud:** *Proovi vahele jäetuid uuesti ▾* avab menüü: kõik vahele jäetud paketid (peale juba olemasolevate ja käsitsi vahele jäetute) või üks vahelejätmise liik, igaüks oma arvuga. Varem võttis see tagasi ainult tagasi lükatud pakette, nii et see näis mitte midagi tegevat. Põhjusega „Maksab raha“ vahele jäetuid kontrollitakse nädala pärast uuesti.
- **Testid:** 13 uut testi (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Parandatud – DLC ja modid ilma põhimänguta
- **Põhimäng tuvastatakse õigesti:** nüüd kontrollitakse ka kogukonna mode (nt *Turok 2: Rok Match*) – Steami poe andmed ei nimeta neile põhimängu, seepärast loeb programm selle poelehelt. Kui Steami rakenduste üksikasjade teenusel on kiire (umbes 200 päringut 5 minuti kohta), küsitakse poelehelt, nii et DLC ei lipsa enam läbi.
- **Paljas HTTP 500 pole enam võimalik puhkeaeg:** Steam keeldub põhimänguta DLC-st tühja HTTP 500-ga. Nüüd kontrollib programm kohe poest; kui põhimäng puudub, jäetakse pakett lõplikult vahele (*vajab põhimängu … – Steam lükkas lunastamise tagasi*) ja see ei loe puhkeaja oletuses. Kui Steam saadab oma lause, näidatakse seda sõna-sõnalt.
- **Vahele jäetud jääb vahele jäetuks:** vahele jäetuna salvestatud paketid ei ilmu pärast nuppu *Proovi kõiki tagasi lükatuid uuesti* enam vahekaardi *Tegemata* ülaossa vana sildiga *Viga*. Ühe paketi käsitsi lunastamine kasutab samu kontrolle.
- **Testid:** 13 uut testi (`test_dlc_base_game.py`), 437 kokku.

## [0.9.1] – 2026-12-19

### Lisatud – Käivitub koos arvutiga ja jätkab pärast taaskäivitust
- **Automaatkäivitus:** *Sätted › Käivita koos arvutiga* lisab selle väljaande sisselogimiskirje (Windowsi registri *Run*, Linuxi automaatkäivituse kaust, macOS-i LaunchAgent; administraatori õigusi pole vaja). Valikud: *ja siis idle edasi* (sees) ootab, kuni Steam käib, lisaks varuaeg (60 s, seatav), ja käivitab uuesti mänguaja ja/või saavutused, kui need enne taaskäivitust käisid; *minimeeritult* (sees). Peatamisnupp kustutab märke (`resume.json`, mõlema väljaande ühine); akna sulgemine mitte, nii et voolukatkestus või Windowsi värskenduse taaskäivitus ei lõpeta enam pikka idlemist.
- **Testid:** 13 uut testi (`test_autostart.py`), 424 kokku.

## [0.9.0] – 2026-12-19

### Dokumentatsioon – Täielik viki
- **12 vikilehte 17 keeles:** installimine, esimesed sammud, mänguaeg, saavutused, tasuta paketid, lisatööriistad, kaugjuhtimine telefonist, sätete ülevaade (iga säte koos vaikeväärtusega), andmed ja privaatsus, KKK ja veaotsing, arendaja juhend.
- **Alati ajakohane:** iga funktsiooni või sätte muudatus uuendab vikit samas pull requestis; uus test (`tests/test_wiki.py`) kontrollib, et iga leht on olemas kõigis keeltes ja et viki lingid töötavad.
- **Programmis endas ei muutu midagi.**

## [0.8.9] – 2026-12-19

### Parandatud – Tasuta paketid jätkavad pärast internetikatkestust
- **Enam pole valesid vigu:** kui internet kaob, ei märgita pakette enam ebaõnnestunuks (poelehe võrguviga). Programm märkab, et Steam pole üldse kättesaadav, näitab teksti „📡 Internetti pole 0:12:34“ ja ootab.
- **Jätkab ise:** see kontrollib iga 10–60 sekundi järel ja jätkab sama paketiga, niipea kui ühendus on tagasi; logi ütleb, millal see kadus ja millal tagasi tuli. Katkestust ei loeta enam Steami keeldumiseks, nii et see ei saa jätta muljet puhkeajast ega häid pakette automaatselt vahele jätta.
- **Poeotsing:** katkestus ei kuluta enam otsingu kordusvaru – otsing jääb pausile ja jätkub sealt, kus see seisma jäi.
- **Testid:** 10 uut testi (`test_offline_resume.py`), 406 kokku.

## [0.8.8] – 2026-12-19

### Dokumentatsioon – Viki esialgu tagasi võetud
- **Tuli liiga vara:** v0.8.7 viki on praegu jälle väljas, et v0.8.9 saaks enne ilmuda. See tuleb täielikuna tagasi versioonis v0.9.0.
- **Programmis endas ei muutu midagi.**

## [0.8.7] – 2026-12-19

### Dokumentatsioon – Täielik viki
- **12 vikilehte 17 keeles:** installimine, esimesed sammud, mänguaeg, saavutused, tasuta paketid, lisatööriistad, kaugjuhtimine telefonist, sätete ülevaade (iga säte koos vaikeväärtusega), andmed ja privaatsus, KKK ja veaotsing, arendaja juhend.
- **Alati ajakohane:** iga funktsiooni või sätte muudatus uuendab vikit samas pull requestis; uus test (`tests/test_wiki.py`) kontrollib, et iga leht on olemas kõigis keeltes ja et viki lingid töötavad.
- **Programmis endas ei muutu midagi.**

## [0.8.6] – 2026-12-19

### Dokumentatsioon – Kogukonna standardid ja viki
- **Kogukonna failid:** uus käitumisjuhend, kaastööjuhend, turvapoliitika (kuidas haavatavusest privaatselt teatada), ligipääsetavuse avaldus ja tugileht – kõik 17 keeles.
- **GitHubi mallid:** vormid veateadete ja funktsioonisoovide jaoks, link privaatsete turvateadete jaoks ja pull requesti kontrollnimekiri.
- **Viki:** avaleht, installimine ja KKK 17 keeles; lehed elavad kaustas `docs/wiki/` ja kopeeritakse iga push’iga automaatselt GitHubi vikisse.
- **Programmis endas ei muutu midagi.**

## [0.8.5] – 2026-12-19

### Lisatud – Statistika ülevaateleht
- **Uus statistika leht:** mängud, mängitud ja kunagi käivitamata, kogu mänguaeg, keskmine ja mediaan mängitud mängu kohta, mänguaja jaotuse graafik ja teie enim mängitud mängud. Saavutused: avatud kõigist, täiuslikud mängud, alustatud mängud ja keskmine läbimine.
- **Konto väärtus nagu SteamDB-s:** teie teegi väärtus tavahinnaga, praeguse hinnaga ja kõigi aegade madalaima hinnaga (IsThereAnyDeali võti), kunagi mängimata mängude väärtus, teie üldine tunnihind, mitu mängu ümardub juba 0.00 €/h-ni, ja kaks loendit: kõige kallimad tunnid ja mängud, mis on peaaegu 0.00 €/h juures. *Laadi hinnad* toob poe hinnad ilma API võtmeta; oma hinnad on alati eesõigusega.
- **Testid:** 6 uut testi (`test_stats_dashboard.py`), 396 kokku.

## [0.8.4] – 2026-12-19

### Turvalisus – Turvalisemad värskendused ja kaugjuhtimine telefonist
- **Kontrollitud värskendused:** sisseehitatud värskendaja laadib alla ainult GitHubist HTTPS-i kaudu, kontrollib SHA-256 kontrollsummat, mille GitHub iga väljalaskefaili kohta avaldab, ja keeldub failist, mis ei klapi – enne kui Setup administraatori õigustega käivitub. Allalaadimised lähevad nüüd värskesse privaatsesse ajutisse kausta ja failinimi ei saa enam sellest välja osutada.
- **Kaugjuhtimine telefonist:** veavastused ei sisalda enam sisemist veateksti (see võis reeta arvuti kaustanimesid) ja valede koodide katsete loend on piiratud, nii et palju oletavaid aadresse ei saa mälu täita.
- **Koodi skannimine kontrollitud:** kõik GitHubi koodiskannimise (CodeQL) 118 leidu vaadati läbi. Need on valehäired: „kontrollimata“ teed tulevad teie enda sätetest, keskkonnamuutujatest, testidest ja ehitusskriptidest ning programme käivitatakse alati ilma käsukestata. Üks, mida tasus tugevdada, parandati: Linuxi AppImage’i asukohta usaldatakse ainult siis, kui see osutab tõesti `.AppImage` failile.
- **Testid:** 6 uut testi värskenduse allalaadimisele (vale kontrollsumma, võõrad hostid, ümbersuunamised, ohtlikud failinimed).

## [0.8.3] – 2026-12-19

### Lisatud – Idlemise siht „tunnihind“
- **Uus siht mängu kohta:** ühe kindla sihtmänguaja asemel võib iga mäng käia, kuni selle tunnihind jõuab eesmärgini (Sätted › Siht). Vaikimisi eesmärk 0.00 €: mäng käib, kuni hind ÷ tunnid ümardub 0.00 €-ni (alla 0,005 €), nt 0,49 € → 98 h, 1,79 € → 358 h. Valikuline ülempiir ei lase kallitel mängudel tuhandeid tunde vajada. Tasuta ja hinnata mängud jäetakse välja.
- **Neli hinnaallikat:** Steami tavahind (vaikimisi), praegune hind koos soodustusega, Steami kõigi aegade madalaim hind (IsThereAnyDeal, vajab teie enda tasuta võtit; ilma selleta kasutatakse tavahinda) või ainult teie enda hinnad. Poe hinnad tulevad ilma API võtmeta ja neid hoitakse päev aega failis `prices_cache.json`.
- **Oma hinnad:** paremklõpsake mängu › *Määra oma hind* või importige CSV (`AppID;price` või `name;price`). Oma hind on alati eesõigusega ja salvestatakse faili `own_prices.json`, mõlema rakenduse ühisesse. Ülevaade näitab iga mängu oma sihti (nt 12,3 / 98).
- **Testid:** 8 uut testi (`test_price_target.py`), 384 kokku.

## [0.8.2] – 2026-12-19

### Turvalisus – Sertifikaadid järele proovitud teekidest
- **Enam pole omatehtud krüptograafiat:** telefoni kaugjuhtimise võtme ja sertifikaadi teeb nüüd pakett `cryptography` (OpenSSL), mitte meie enda kõverate matemaatika.
- **Teie jaoks ei muutu midagi:** samad failid, seotud telefonid töötavad edasi, sõrmejälg muutub ainult siis, kui uue sertifikaadi aeg on niikuinii käes.
- **Lähtekoodist käivitamine:** `start.bat` / `start.sh` installivad paketi `cryptography` ise, kui see puudub; ilma selleta käib kaugjuhtimine krüptimata ja ütleb seda logis.
- **Testid:** sertifikaatide testid ümber kirjutatud (kontrollitud OpenSSL-iga), 376 kokku.

## [0.8.1] – 2026-12-19

### Muudetud – Nutikamad ajahinnangud (ETA)
- **Tasuta paketid etappidena:** hinnang jagab tegemata loendi nüüd oodatavateks lunastamisteks ja kiireteks vahelejätmisteks (õpitud teie käitustest) ja lähtub Steami tegelikust piirangust, umbes 30 litsentsi 90 minuti kohta (≈ 20 tunnis), mitte rakenduse enda loenduri sättest. Seejärel läheb see üle teie mõõdetud kiirusele; viimased päevad loevad rohkem kui vanad.
- **Päevarütm:** programm õpib, millistel tundidel see tegelikult käib. Lõpuaeg on nüüd päris kalendrikuupäev, mitte „kui arvuti kunagi ei magaks“.
- **Selgitus hiire all:** viige hiir ETA-kaardile, et näha iga etappi: tegemata paketid, oodatavad lunastamised ja vahelejätmised, mõõdetud kiirus, puhas käimisaeg, teie rütm ja realistlik vahemik (alates – kuni).
- **Mänguaeg ja saavutused:** kuni tasuta paketid käivad, näitab kaart ka seda, kui kaua läheb koos alles saabuvate mängudega. Saavutused õpivad lõpetatud mängudest käivitusaja ja sekundid saavutuse kohta (tilluke lineaarne mudel – üks tehisneuron).
- **Ühine õppimisfail:** mõlemad programmid loevad ja kirjutavad nüüd sama faili `eta_stats.json` (versioon 2) ja hoiavad teineteise andmed alles.
- **Testid:** 5 uut testi, 376 kokku.

## [0.8.0] – 2026-12-19

### Lisatud – Valikuline teegi koristamine, nutikam tasuta litsentside koristamine
- **Korrasta kollektsioonid (valikuline):** uus nupp sätetes ehitab Steami lisakollektsioone teie märgitud reeglite järgi: poe põhižanr, mänguaeg (mitte kunagi / alla 1 h / 1–10 h / üle 10 h), sellesse arvutisse installitud, tasuta litsentsid / rakendused ja 100% saavutusi. Vaikimisi ei juhtu midagi. Teie enda kollektsioone ja järjestust ei puudutata kunagi: rakendus kirjutab ja eemaldab ainult enda loodud kollektsioone (märgitud nime eesliitega). Steam peab olema suletud, iga kirjutamine teeb enne varukoopia ja *Taasta varukoopia* paneb selle tagasi.
- **Tasuta litsentside koristamine teab, mis pakett on:** uus veerg *Liik* (mäng, demo, DLC, tarkvara, muu) ja veerg *Saavutused*, loetud Steami poest ja hoitud 30 päeva vahemälus, lisaks liigi filter, nt ainult *Demo*.
- **Saavutustega mängud on kaitstud:** *Kaitse saavutustega mänge* on vaikimisi sees. Sellised litsentsid on hallid, neid ei saa valida ja need jäävad eemaldamisest välja, nii et saavutustega tasuta mängud jäävad, demod aga võivad minna.
- **Testid:** 12 uut testi (`test_collections_tidy.py, test_license_cleanup.py`), 371 kokku.

## [0.7.9] – 2026-12-19

### Parandatud – Käivate mängude tunnid liiga suured
- **Käivate mängude tunnid:** kui mäng idles, liitis ülevaade Steami arvule kogu käimisaja. Kuid teeki värskendatakse iga paari minuti järel ja Steami arv sisaldab juba osa käitusest – nii loeti seda kaks korda. Mäng näitas nt 30,8 / 26 h, kuigi sellel oli tegelikult 25,9 h, ja tundus, et sihi juures peatumine ei tööta. Peatumine ise oli alati õige (iga mäng käib ainult sihini + 6 min). Nüüd näitab loend *tunnid alguses + käidud aeg* (Steami arv kehtib ainult siis, kui see on suurem).
- **Testid:** 3 uut testi (`test_live_hours.py`), 348 kokku.

## [0.7.8] – 2026-12-19

### Lisatud – Salvestuste haldur
- **Salvestused:** uus nupp sätetes loetleb iga mängu, millel on selles arvutis Steami pilve salvestusi (failid, suurus, viimane muudatus). Varundage valitud mängud või kõik ZIP-failidena teie valitud varukoopiate kausta, hoidke mängu kohta alles uusimad N ja taastage mis tahes varukoopia. Salvestuste viimiseks teise arvutisse kopeerige varukoopiate kaust, valige see seal ja taastage. Mõlemad rakendused kasutavad sama ZIP-vormingut.
- **Turvaline taastamine:** enne iga taastamist varundatakse praegused failid (neid turvakoopiaid ei koristata kunagi), failid, mida varukoopias pole, jäetakse rahule, ohtlikest teedest ZIP-is keeldutakse ja rakendus hoiatab, kui Steam veel käib.
- **Parandatud:** andmekausta kõrval olev avamisnupp näitas alates versioonist v0.7.6 kettaruumi nupu teksti.
- **Testid:** 12 uut testi (`test_savegames.py`), 345 kokku.

## [0.7.7] – 2026-12-19

### Turvalisus – Krüptitud kaugjuhtimine telefonist
- **HTTPS arvuti enda sertifikaadiga:** telefoni kaugjuhtimine käib nüüd krüptitult (TLS). Programm teeb esimesel käivitamisel oma sertifikaadi; mõlemad programmid jagavad seda (`remote_tls_cert.pem` faili `config.json` kõrval).
- **Kinnistamine:** QR-kood kannab sertifikaadi sõrmejälge. Telefonirakendus võtab vastu ainult selle sertifikaadi, nii et keegi samas Wi-Fi-võrgus ei saa pealt kuulata ega teie arvutina esineda. *Sätted → Kaugjuhtimine telefonist* näitab sõrmejälge.
- **Uus sertifikaat – teie valite:** *mitte kunagi*, *iga programmi käivitusega* (vaikimisi) või *iga X päeva/nädala järel*. Seotud telefonid võtavad uue ise üle, kaitstuna QR-koodi saladusega – uut skannimist pole vaja.
- **Brauser:** veebipõhine kaugjuhtimine näitab iga sertifikaadi kohta ühekordset hoiatust (omatehtud, mitte sertifitseerimiskeskuselt); see on ootuspärane. Krüptimise saab välja lülitada.
- **Testid:** 11 uut testi, 344 kokku.

## [0.7.6] – 2026-12-19

### Lisatud – Kettaruum ja installid
- **Kettaruum ja installid:** uus nupp sätetes avab akna iga Steami teegi kaustaga (vaba ruum ja täituvusriba), iga installitud mänguga suuruse järgi koos viimase mängimise kuupäevaga, nupuga *Ava kaust* ja nupuga *Desinstalli Steamis* (desinstallib Steam).
- **Jäägid:** enam installimata mängude varjutajate vahemälu ja Töökoja failid, lisaks hüljatud allalaadimised ja ajutised kaustad, koos suurustega. Valitud jäägid lähevad ainult prügikasti (Windowsi, macOS-i või Linuxi oma) – neid ei kustutata kunagi lõplikult ja mängukausta mitte kunagi.
- **Testid:** 7 uut testi (`test_storage.py`), 333 kokku.

## [0.7.5] – 2026-12-19

### Lisatud – Soovinimekiri ja pakkumiste alarm
- **Soovinimekiri:** uus nupp *Soovinimekiri …* tasuta pakettide vahekaardil näitab teie Steami soovinimekirja tänaste hindade, allahindluste ja iga soodusmüügi lõpuga – suurim allahindlus enne. Topeltklõps avab poelehe.
- **Pakkumiste alarm:** määrake väikseim allahindlus (vaikimisi 50%) ja/või hinnapiir ning kui sageli kontrollitakse (tundides, 0 = väljas). Uued pakkumised kirjutatakse logisse üks kord hinna kohta; kui soodusmüük lõpeb, unustatakse mäng, nii et järgmisest teatatakse uuesti (`wishlist_alerts.json`). Töötab ilma tasuta pakettide sisselogimiseta – soovinimekiri peab olema avalik või Web API võti sisestatud.
- **Testid:** 8 uut testi (`test_wishlist.py`), 326 kokku.

## [0.7.4] – 2026-12-19

### Lisatud – Lunastage palju Steami tootekoode korraga
- **Tootekoodide lunastamine:** uus nupp *Lunasta tootekoode …* tasuta pakettide vahekaardil avab akna. Kleepige mis tahes tekst (e-kiri, komplekti leht, loend) – rakendus leiab sellest iga Steami tootekoodi ja lunastab need teie kontole üksteise järel, paarisekundiliste vahedega, kasutades tasuta pakettide sisselogimist.
- Iga kood näitab oma tulemust (lunastatud, juba olemas, vigane, juba kasutatud, põhimäng puudub, piirkonnalukk …). Kui Steami tunnipiirang on täis, peatub rakendus ja ülejäänud jäävad olekusse *ootel*. Ajaloofail `keys_redeemed.json` hoiab koode ainult lühendatult (`ABCDE-*****-*****`).
- **Testid:** 8 uut testi (`test_key_redeem.py`), 318 kokku.

## [0.7.3] – 2026-12-19

### Lisatud – Steami enda steamclient64.dll
- **Steami enda teek:** peale mängu `steam_api64.dll`-i saab rakendus nüüd Steamiga rääkida Steami kliendi enda teegi `steamclient64.dll` kaudu (nagu teeb Steam Achievement Manager). See sobib alati teie Steami versiooniga ega vaja ühtegi installitud mängu.
- *Automaatne* (vaikimisi) kasutab edasi mängu `steam_api64.dll`-i ja läheb Steami enda teegile üle ainult siis, kui ühtegi ei leita. Sätetes saab valida, et alati kasutatakse Steami enda oma.
- **Testid:** 8 uut testi (`test_steamclient.py`), 310 kokku.

## [0.7.2] – 2026-12-19

### Lisatud – Paus, kuni te ise mängite
- **Paus, kuni te ise mängite:** iga 10 sekundi järel vaatab rakendus, millised Steami rakendused käivad (Windowsi register, Linuxi registry.vdf). Kui käib mäng, mida see rakendus ei käivitanud, jäävad mänguaeg, saavutused ja kaartide kogumine pausile – nende mängud peatuvad ja pooleli jäänud lähevad juba käidud ajaga järjekorra algusesse tagasi.
- Kui teie mäng on olnud umbes 20 sekundit suletud, jätkub kõik ise. Alati käivad tööriistad (Wallpaper Engine, SteamVR, levitatavad paketid, Linuxi käituskeskkonnad) ei loe; lisage AppID-sid väljale *Ei loe mängimiseks*. Vaikimisi sees, sätetes välja lülitatav.
- **Testid:** 8 uut testi (`test_play_detect.py`), 302 kokku.

## [0.7.1] – 2026-12-19

### Lisatud – Koguge kogumiskaarte
- **Koguge kogumiskaarte:** uus nupp *Kogumiskaardid* mänguaja vaates loeb teie märkide lehte aadressil steamcommunity.com (tasuta pakettide vahekaardi sisselogimisega) ja loetleb iga mängu, kust kaarte veel langeb, vähim kaardilangusi enne.
- *Alusta kogumist* idleb korraga kuni N neist mängudest (vaikimisi 4), vaatab iga paari minuti järel (vaikimisi 20) märkide lehte uuesti, peatab mängud, mille kaardid on otsas, ja käivitab järgmised, kuni kaardilangusi enam pole. Välistatud mängud jäetakse välja; kogumine jagab teiste režiimidega Steami 32 mängu piiri.
- **Testid:** 10 uut testi (`test_card_farming.py`), 294 kokku.

## [0.7.0] – 2026-12-19

### Lisatud – Tasuta litsentside koristamine
- **Tasuta litsentside koristamine:** uus nupp *Korista tasuta litsentsid …* tasuta pakettide vahekaardil loetleb teie Steami konto tasuta litsentsid, mida Steam lubab eemaldada – sama loend nagu Steamis konto litsentside lehel – otsingu ja filtriga *ainult selle rakenduse lunastatud*.
- Valige read, kinnitage ja need eemaldatakse ükshaaval lühikese pausiga. Midagi ei eemaldata iseenesest. Eemaldatud pakette ei lunasta tasuta pakettide käitus ega valvur uuesti; tagasi saab paketi ainult siis, kui see on veel tasuta.
- **Testid:** 6 uut testi (`test_license_cleanup.py`), 289 kokku.

## [0.6.9] – 2026-12-19

### Lisatud – Valvur ajutiste kingituste jaoks
- **Valvur:** uus rida tasuta pakettide vahekaardil küsib Steami poest iga paari tunni järel (teie valite, mitme, 0 = väljas), millised tasulised mängud on praegu 100% alla hinnatud – jäädavalt tasuta – ja lunastab uued ise, kuni rakendus on lahti. Tasuta mängitavad jäetakse välja.
- See peab kinni teie aktiveerimiste piirangust, jätab vahele selle, mis teil on, mis on juba lunastatud või vahele jäetud, ja ainult teatab leidudest, kui automaatne lunastamine on väljas või te pole sisse logitud. *Kontrolli kohe* käivitab selle kohe; rida näitab järgmist ja viimast kontrolli. Vaikimisi väljas; mõlemad rakendused jagavad faili free_watch.json.
- **Testid:** 7 uut testi (`test_free_watch.py`), 283 kokku.

## [0.6.8] – 2026-12-19

### Lisatud – Saavutuste loomulik avamine
- **Ava loomulikult:** uus lüliti sätetes avab kõige levinumad saavutused enne – selle järgi, kui paljudel mängijatel maailmas need on –, nii et teie profiil täitub nagu päris mängijal, mitte mängu sisemises järjekorras.
- **Juhuslikud pausid:** välja *Vahe* kõrval on nüüd väli *kuni*. Kui see on vahest suurem, on iga paus kahe saavutuse vahel juhusliku pikkusega nende kahe vahel (nt 5–30 minutit). Eelvaade ja kinnitus ütlevad seda. Mõlemad on vaikimisi väljas; vana käitumine jääb samaks.
- **Testid:** 4 uut testi (`test_natural_unlock.py`), 276 kokku.

## [0.6.7] – 2026-12-19

### Lisatud – Saavutuste vaade iga mängu kohta (üksikute avamine või lukustamine)
- **Paremklõpsake mängu → Näita saavutusi:** aken loetleb mängu kõik saavutused koos oleku, kirjelduse, avamise kuupäeva ja sellega, kui paljudel mängijatel maailmas see on. Kaasas on otsing ja filter *Kõik / Avatud / Lukus*. Tekstid tulevad teie Steami kliendi keeles.
- **Avage või lukustage uuesti täpselt see, mille valite** – kinnitusega, kohe Steamis salvestatuna. Uuesti lukustamine (nagu Steam Achievement Manageris) eemaldab ka avamise kuupäeva. Kaitstud 🔒 saavutused (neid tohib muuta ainult mängu server) jäetakse välja. Automaatkäitused ei puuduta saavutusi endiselt kunagi omal algatusel.
- **Kuidas see töötab:** tööprotsessil on kaks uut režiimi, `--list-achievements` ja `--unlock` / `--lock` saavutuste nimedega; Steam näitab mängu lugemise või salvestamise ajal paar sekundit käivana.
- **Testid:** 8 uut testi (`test_achievement_view.py`), 272 kokku.

## [0.6.6] – 2026-12-19

### Lisatud – Tasuta paketid: ainult kingitused, demod päriselt väljas
- **Ainult kingitused (−100%):** uus filter jätab välja alati tasuta (tasuta mängitavad) mängud ja hoiab ainult ajutised kingitused – need, mis jäävad lunastatuna teile igaveseks. Rakendus küsib Steami poest vahetult enne lunastamist (vastuseid hoitakse nädal aega failis `appdetails_cache.json`).
- **Demod päriselt väljas:** kui *Demod* on välja lülitatud, tuntakse Steami otsingust läbi lipsavad demod nüüd poe üksikasjade järgi ära ja jäetakse samuti välja. Mõlemad filtrid ainult peidavad pakette ja neid ei salvestata kunagi vahelejätmistena, nii et väljalülitamine toob kõik tagasi.
- **Testid:** 5 uut testi (`test_cost_filter.py`), 264 kokku.

## [0.6.4] – 2026-12-19

### Turvalisus – Steami sisselogimisküpsised Windowsi mandaadihalduris
- **Küpsised pole enam selgel kujul:** Windowsis elavad tasuta pakettide kaks Steami küpsist (`sessionid`, `steamLoginSecure`) nüüd Windowsi mandaadihalduris (*juhtpaneel › mandaadihaldur › Windowsi mandaadid*, kirje `SteamIdleAutomation/FreePackagesCookies`), krüptituna teie Windowsi sisselogimisega. `config.json` hoiab ainult tühje välju, nii et kopeeritud või sünkroonitud andmekaust ei kanna enam teie Steami sisselogimist.
- **Automaatselt kolitud:** küpsised, mille vanem versioon faili `config.json` jättis, kolitakse sinna järgmisel käivitamisel ja eemaldatakse failist. Mõlemad programmid jagavad kirjet, nii et ühest sisselogimisest piisab. Küpsiste salvestamise väljalülitamine kustutab selle. macOS ja Linux jäävad esialgu vana viisi juurde.
- **Testid:** 7 uut testi (`test_credstore.py`), 259 kokku.

## [0.6.3] – 2026-12-19

### Lisatud – Kaitstud saavutused ja tagastuskaitse
- **Kaitstud saavutused jäetakse vahele:** mõnda saavutust saab anda ainult mängu enda server (Steam Achievement Manager nimetab neid sõnaga *protected*). Rakendus loeb need Steami kohalikust vahemälust (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), ei püüa neid enam avada ja loeb mängu lõpetatuks, kui jäänud on ainult kaitstud. Loend näitab neid kujul `🔒 n`.
- **Tagastuskaitse:** Steam maksab mängu eest raha tagasi 14 päeva jooksul pärast ostu, kui seda on mängitud alla 2 tunni. Mängud, mida rakendus näeb esimest korda, jäetakse nüüd rahule, kuni on möödas 14 päeva või täis 2 tundi, nii et idlemine ei söö kunagi teie tagastustähtaega. Rakendus jätab meelde, millal see iga mängu esimest korda nägi (`first_seen.json`, mõlema programmi ühine); kõige esimesel käivitamisel loeb iga mäng vanaks, nii et midagi ei hoita kinni. Tasuta litsentsid ei loe ja mängu käsitsi käivitamine töötab endiselt. Säte: *Tagastuskaitse* (sees), päevad ja tunnid seatavad.
- **Testid:** 8 uut testi (`test_refund_protected.py`), 252 kokku.

## [0.6.2] – 2026-12-19

### Lisatud – Tasuta paketid: kontroll enne lunastamist
- **Olemasolevad mängud otse teie Steami kontolt:** üks päring Steamile (`/dynamicstore/userdata`) loetleb iga teie rakenduse ja paketi, lisaks soovinimekirja ja eiramisloendi. Pakette, mis teil juba on, enam ei proovitagi. Sätetes vaikimisi sees.
- **Eelkontroll:** enne lunastamist küsib rakendus Steami poest, kas pakett on DLC või heliriba, mille põhimängu teil pole, või puudub sellel teie konto jaoks poeleht (piirkonnalukk, eemaldatud). Need jäetakse kohe vahele ja salvestatakse koos põhjusega, nii et need ei kuluta ühtegi umbes 30 aktiveerimisest 90 minuti kohta. Vastuseid hoitakse nädal aega (`appdetails_cache.json`). Säte: *Eelkontroll* (sees).
- **Uued filtrid:** *Jäta eiratud mängud välja* (sees) ja *Ainult soovinimekiri* (väljas). Need ainult peidavad pakette ja neid ei salvestata vahelejätmistena, nii et väljalülitamine toob kõik tagasi.
- **Testid:** 9 uut testi (`test_store_userdata.py`), 244 kokku.

## [0.6.1] – 2026-12-19

### Lisatud – Kaasaskantavad versioonid Linuxile ja macOS-ile
- **Linuxi AppImage:** igal väljalaskel on nüüd `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` ja `…-linux-arm64-Portable.AppImage` – üks fail, `chmod +x`, topeltklõps. Midagi ei installita; `.tar.gz` ja `.deb` jäävad nagu varem.
- **macOS-i kaasaskantav ZIP:** `…-Python-Tkinter-macos-arm64-Portable.zip` sisaldab sama ad hoc allkirjastatud rakendust `SteamIdleAutomation.app` nagu `.dmg`, lisaks lühikest esmakäivituse juhist. Pakkige lahti, hoidke kus tahes, käivitage (esimesel korral: paremklõps → *Open*).
- **Andmekaust AppImage’i kõrval:** AppImage käib ajutisest kaustast, mis muutub iga käivitusega. Programm kasutab nüüd oma kaustana kausta, kus on `.AppImage` fail, nii et andmekausta valik *Programmi kõrval* ja selle kõrvale pandud `libsteam_api.so` töötavad.
- **Kontrollitud igas pull requestis:** uus kontroll ehitab AppImage’i (x86_64 + ARM64) ja macOS-i ZIP-i ning teeb neile kiirkatse. 4 uut testi (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Parandatud – Tasuta paketid: Steami tegelik piirang ja selged veateated
- **Enam pole sisselogimise ringkäiku:** Steami HTTP 403 tähendab nüüd *see pakett on teie kontole blokeeritud* (piirkonnalukk või kasutusest kõrvaldatud), mitte *välja logitud*. Varem pani üksainus selline pakett (nt SubID 105502) rakenduse sisselogimist tuhandeid kordi uuendama. Hädapidur peatab töövoo ka siis, kui seanssi on 10 minuti jooksul uuendatud 3 korda.
- **Steami tegelik piirang:** umbes 30 tasuta litsentsi 90 minuti kohta, mitte 50 tunnis. Rakendus loeb oma aktiveerimisi (mõlemal programmil ühised) ja teeb ise pausi, enne kui Steam keeldub. Sätted: *Steami piirang: aktiveerimisi kõige rohkem* ja ajavahemik minutites, 0 = väljas, vabalt seatav. Uued installid algavad väärtustega 30 / 90; olemasolevad hoiavad 50 / 60, kuni te seda muudate.
- **Kõik 84 Steami tulemuskoodi:** iga vastus liigitatakse enne oma numbri järgi (olemas, piirang, põhimäng puudub, pole saadaval, ajutine, konto) ja märkuste veerg näitab Steami teadet rakenduse keeles – sõna-sõnalt, kui Steam saadab vealehe. Paketid, mis vajavad põhimängu või on piirkonnalukus, jäetakse kohe vahele, mitte ei proovita uuesti.
- **Väiksem logi:** üle 10 MB läinud logifail nimetatakse ümber kujule `.1` (alles hoitakse kõige rohkem 3 vana faili).
- **Logi piirid teie valikul (logi vahekaart):** jagage logi mis tahes suuruse juures või mitte kunagi, hoidke alles mis tahes arv vanu osi (0 = kõik, vanim läheb enne). Vihje selgitab, et ilma jagamiseta ei kustutata midagi automaatselt ja ruumi vabastab ainult „Tühjenda fail“. „Tühjenda fail“ eemaldab nüüd ka vanad osad; logitase kolis sätetest logi vahekaardile.
- **Testid:** 21 uut testi (`test_claim_limits.py`), 231 kokku.

## [0.5.9] – 2026-12-18

### Lisatud – otsinguväli igas veerus
- **Otsing veeru kaupa:** igal tabelil on nüüd kohe veerupealkirjade juures otsinguväljade rida – tippige väljale *Nimi*, *AppID*, *Mänguaeg*, *Olek* … ja alles jäävad ainult sobivad read. Mitu välja töötavad koos.
- **Väike otsingukeel:** tavaline tekst (suurtähed ja sõnade järjekord ei loe), `!demo` peidab vasted, `>20`, `<5`, `>=`, `<=`, `=` ja `5..10` võrdlevad lahtri esimest arvu (tunnid, %, saavutused), `a | b` leiab kumma tahes. *Esc* tühjendab välja; aktiivsed väljad on esile tõstetud.
- **Kus:** teegi tabel (⏱ Mänguaeg / 🏆 Saavutused) ja 🎁 Tasuta pakettide tabel. Käivad mängud uuenevad ka siis, kui filter on peal; veerg *#* hoiab kohta kogu loendis.
- **Testid:** 10 uut testi (`test_column_filter.py`), 209 kokku.

## [0.5.8] – 2026-12-18

### Lisatud – Ühine Setup Windowsile
- **Üks Setup mõlemale programmile:** uus `SteamIdleAutomation-v…-Combo-Setup.exe` installib Python/Tkinteri ja Flutter/Darti ühe korraga. Igal programmil on endiselt oma nimi, kaust, menüü Start kirje, desinstallija ja värskenduste kontroll – ühine Setup ainult käivitab kaks tavalist Setupi vaikselt üksteise järel.
- **Ühtlasi värskendaja:** uuesti käivitatuna värskendab see juba installitud programmid nende olemasolevas kaustas ja samale kasutajale või samadele kasutajatele. Leht *Valmis* näitab, mis toimub, nt *värskendus 0.5.7 → 0.5.8* või *uus install*.
- **Valige:** mõlemad on märgitud; eemaldage linnuke sellelt, mida te ei soovi. Töölaua ikoonid ja käivitamine pärast installimist on valikulised.
- **Iga Setup on ühtlasi värskendaja:** Python/Tkinteri ja Flutter/Darti Setup märkavad nüüd olemasolevat installi ja küsivad ainult vajalikku – litsentsi, kausta, menüü Start ega ülesannete lehti enam ei tule. Need hoiavad alles kausta, otseteed ja installiviisi, sulgevad käiva programmi ja näitavad enne kohapeal värskendamist teksti *Värskendus 0.5.7 → 0.5.8*. Sätted ja edenemine jäävad.
- **Kontrollitud igas pull requestis:** Windowsi test ehitab ühise Setupi asendus-Setupidega, käivitab selle kaks korda (installimine, värskendamine) ja kontrollib kahte eraldi programmi kahes kaustas.

## [0.5.7] – 2026-12-18

### Lisatud – Kaugjuhtimine telefonist
- **Juhtige telefonist:** *Sätted → Kaugjuhtimine telefonist*. Lülitage see sisse, skannige QR-kood ja telefoni brauser näitab ülevaadet: edenemine, järelejäänud aeg, käivad mängud ja käivitamine/peatamine režiimidele ⏱ Mänguaeg, 🏆 Saavutused ja 🎁 Tasuta paketid.
- **Nagu rakendus avakuval:** iPhone’is *Share → Add to Home Screen*, Androidis *Install app*. Tume Steami ilme, inglise ja saksa keeles.
- **Loendid ja üksikud mängud:** mänguaeg, saavutused ja tasuta paketid otsingu ja filtritega; käivitage või peatage mäng ühe puudutusega; muutke samaaegsete mängude arvu; lugege logi.
- **Teavitused:** käitus algas, lõppes või peatati, mäng jõudis sihini, pakette lisati.
- **Turvaline:** vaikimisi väljas. Iga päring vajab 8-märgilist sidumiskoodi; 10 valet koodi lukustavad selle aadressi minutiks; *Uus kood* katkestab ühenduse kõigi telefonidega. Saavutused algavad alles pärast kinnitust telefonis. Teel olles: Tailscale.
- **Üks kaugjuhtimine mõlemale programmile:** Python/Tkinter ja Flutter/Dart pakuvad sama lehte ja sama API-t.
- **Valmis natiivse rakenduse jaoks:** dokumenteeritud, versioonidega API (`docs/REMOTE_API.md`) võimaluste loendi, tõuketeadete sündmustevoo ja QR-vorminguga, mida rakendus lugeda oskab.
- **Testid:** 13 uut testi (`test_remote_server.py`), 191 kokku.

## [0.5.6] – 2026-12-18

### Parandatud – Üks loend käivitamise järjekorras ja olekute vahekaardid saavutustele
- **Alguses pole enam peidetud mänge:** sihtmänguajaga otsustavad ainult Steami tegelikud tunnid, mis on lõpetatud. Varasema käituse failis `done.json` loetletud mängud paistsid tegemata, kuid jäeti alguses vaikselt vahele (näiteks 30 mängu, millel oli 26 tunnist 25,x).
- **Üks loend, mis tehakse läbi ülalt alla:** režiimis ⏱ Mänguaeg on käivad, ootavad ja tegemata mängud ühes loendis valitud järjekorras. Käiv mäng ei hüppa enam üles plokki; see on seal, kuhu selle tunnid ta panevad, ja tõuseb reaalajas.
- **Saavutuste vahekaardid:** tabeli kohal on *Kõik*, *Avamata*, *Valmis*, kontrollitud ja kaitstud ning *Vahele jäetud*, nagu tasuta pakettide vahekaardid. Need asendavad eraldi akna *Näita loendit*.
- **Tasuta paketid:** vahele jäetute link avab eraldi akna asemel vahekaardi *Vahele jäetud*; tagasi lükatute uuesti proovimine on vahekaartide kõrval.
- **Testid:** 178 kokku.

## [0.5.5] – 2026-12-18

### Lisatud ja parandatud – Mänguaja järjekord ja kindel peatumine sihi juures
- **Järjekord režiimile ⏱ Mänguaeg:** uus järjekorraväli tabeli kohal: *Vähim aega jäänud enne* (vaikimisi – sihile lähimad mängud algavad esimesena), *Enim aega jäänud enne*, *nimi A → Z / Z → A* ja *juhuslik* (koos nupuga *Sega uuesti*). See järjestab tabeli ja käivitusjärjekorra ühtemoodi ja salvestatakse kui `playtime_order`.
- **Ootavad mängud on tegelikus käivitamise järjekorras:** tabel loetles need nime järgi, nii et järgmised mängud tundusid juhuslikud. Järgmisena käivituv mäng on nüüd alati üleval.
- **Uued mängud hoiavad järjekorda:** automaatse värskendusega leitud mängud lähevad valitud järjekorras oma kohale, mitte lõppu.
- **Mitte kunagi üle sihi:** ootavad mängud saavad iga värskendusega oma värske mänguaja, nii et mujal mänguaega saanud mängu ei käivitata enam vana, liiga pika järelejäänud ajaga. Juba sihini jõudnud mängud jäetakse kõrvale ja neid ei käivitata kunagi.
- **Testid:** 12 uut testi (`test_playtime_order.py`), 175 kokku.

## [0.5.4] – 2026-12-18

### Parandatud – kogu teek leitakse jälle üles (üle 1500 nimetuse umbes 600 asemel)
- **Steami uus vahemälu vorming:** uuemad Steami kliendid ei hoia kohalikku rakenduste loendit enam ühes failis (`appcache/appinfo.vdf`), vaid 256 väikeses failis (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Rakendus seda vormingut ei tundnud, ei leidnud ühtegi kohalikku nimetust ja näitas ainult seda, mille tagastab Steam Web API (umbes 600 olemasolevat ja mängitud mängu). Tasuta litsentsid, mängimata tasuta mängud, tööriistad ja tarkvara kohalikust Steami kliendist on tagasi.
- Vanemad ühe failiga Steami kliendid töötavad edasi.
- **Testid:** 2 uut testi, 163 kokku.

## [0.5.3] – 2026-12-18

### Lisatud – omaette programm oma nime, muudatuste logi ja värskenduste kontrolliga
- **Kõikjal selge nimi:** akna pealkiri, Windowsi rakenduste loend, menüü Start ja töölaua otsetee on nüüd *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Vanad otseteed nimega *(Python)* asendatakse värskendamisel.
- **Oma muudatuste logi:** see fail. Flutter/Darti programmil on oma (`CHANGELOG-Flutter.md`).
- **Värskenduste kontroll:** käivitamisel otsib rakendus uuemat väljalaset ja näitab ainult selle programmi muudatusi. *Värskenda kohe* laadib alla ja käivitab selle enda Setupi; kaasaskantavad koopiad avavad allalaadimislehe. Sätted: *Otsi käivitamisel selle rakenduse uuemat versiooni* ja *Otsi kohe värskendusi*.
- **Uued failinimed:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Testid:** 7 uut testi (`test_updater.py`), 161 kokku.

## [0.5.2] – 2026-12-16

### Parandatud – puhtad Windowsi paketid, tegelikud saavutuste arvud ja õige versiooninumber
- **Python ja Flutter ei kirjuta teineteist enam üle:** mõlemad Windowsi installiprogrammid kasutasid sama AppId-d, kausta ja otsetee nime, nii et ühe installimine asendas teise ja otsetee võis käivitada vale rakenduse. Pythoni väljaandel on nüüd oma AppId, kaust ja otsetee *Steam Idle Automation (Python)*; Flutteri väljaanne installib end nimega *Steam Idle Automation (Flutter)* ja eemaldab oma kaustast vanad Pythoni jäägid.
- **Selged failinimed:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` ja `…-Python-Portable.exe`.
- **Saavutuste arvud laaditakse kogu teegile:** Flutteri rakendus küsis Steamilt üks kord mängu kohta (korraga umbes 1800 päringut); enamikku neist Steam pidurdas ja need mängud jäid kujule *avamata (?)*. Nüüd küsib see 100 mängu päringu kohta nagu Pythoni rakendus, proovib pidurdatud päringuid kasvavate vahedega uuesti ja saavutusteta mängud (eraldi serverid, tööriistad) tuntakse sellistena ära.
- **Kõikjal õige versioon:** akna pealkiri ja külgriba näitasid püsivat *v2.2* / *v2.3*; nüüd tuleb versioon ühest konstandist.
- **Testid:** 2 uut Flutteri testi (`ach_counts_test.dart`), 43 kokku.

## [0.5.0] – 2026-12-15

### Lisatud – Pythoni rakendus: loendi järjekord, olekute vahekaardid ja klõpsatavad paanid tasuta pakettidele
- **Loendi järjekord** samade 8 valikuga nagu Flutteri rakenduses: saavutused (enim/vähim enne), nimi A–Z / Z–A, AppID (uusimad/vanimad enne), olek ja juhuslik. See järjestab ümber ainult juba laaditu – uut poeotsingut pole.
- **Olekute vahekaardid** tasuta pakettide tabeli kohal: *Kõik*, *Tegemata*, *Lisatud* ja *Vahele jäetud*, igaüks oma arvuga.
- **Klõpsatavad paanid:** vastete paan näitab kõiki, *Lisatud* hüppab lisatute ja *Jäänud aeg* tegemata pakettide juurde.
- **Eraldi poeotsingu järjekord** (asjakohasus, uusimad, parimad arvustused), salvestatud kui `free_store_sort_by`. Vanad sätted kolivad automaatselt, nii et mõlemad rakendused loevad välja `free_sort_by` nüüd ühtemoodi (loendi järjekord).
- **Salvestamine hoiab teise rakenduse sätted alles:** Pythoni rakendus ei viska faili `config.json` salvestades enam ära võtmeid, mida tunneb ainult Flutteri rakendus.
- **Testid:** 8 uut testi (`test_free_view.py`), 154 Pythoni testi kokku.

## [0.4.1] – 2026-12-14

### Parandatud
- **Maksimeeritud akna sulgemisnupu läbiklõps Windows 10/11 HiDPI ja mitme monitoriga süsteemides (`src/steam_idle/app.py`):**
  - Enne `tk.Tk()` loomist lülitatakse sisse Windowsi natiivne **Per-Monitor V2 DPI Awareness** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` koos varuvariandiga) ning akna mõõdud ja tabeli ridade kõrgused skaleeritakse puhtalt funktsiooniga `get_ui_scale()`. See kaotab Windows 10/11 eri DPI-dega tabamuse nihke, mille tõttu klõps maksimeeritud akna ülemise parema nurga nupul **X** võis minna läbi ja sulgeda selle taga oleva maksimeeritud akna (nt brauseri), ning teeb kasutajaliidese 4K/HiDPI ekraanidel teravaks.
  - Funktsiooni `on_close()` lisati topeltsisenemise kaitse (`_closing`) ja 50 ms viitega `root.destroy()`, nii et Windows lõpetab sündmustsükli `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` alati meie aknas, enne kui see kaob.

## [0.4.0] – 2026-12-14

### Lisatud ja täiustatud
- **Tasuta pakettide otseedastus mänguaega ja saavutustesse reaalajas (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Iga pakett, mille lõim **🎁 Tasuta paketid** edukalt lunastab – olgu pidevast töövoost, varasest puhkeaja proovist või paremklõpsuga üksikust lunastamisest –, antakse nüüd **kohe reaalajas (0 ms)** otse loendisse `self.games` ning mõlemasse ülevaatetabelisse **⏱ Mänguaeg** ja **🏆 Saavutused**, näidikutesse ja lõpuaegadesse (ka siis, kui mänguaeg/saavutused ei käi, ilma käsitsi uuesti laadimata ja Steami Web API vahemälu ootamata).
  - Käivad **⏱ Mänguaja** ja **🏆 Saavutuste** plaanurid saavad äsja lunastatud mängu otse oma käivasse järjekorda (saavutuste valitud järjestust järgides); **⏸ Ooterežiimis** plaanurid ärkavad automaatselt pärast lühikest 2,5 s viidet, et kohalik Steami klient oleks uue litsentsi enne `SteamAPI_Init` kutset kirja pannud.
  - `_merge_live_library()` hoiab äsja saabunud mängud alles ka siis, kui Steam Web API vastused maha jäävad, nii et äsja lunastatud mäng kunagi ei vilgu ära, ja ainult SubID-ga impordid panevad automaatselt järjekorda taustal tehtava teegi ühtlustamise.

## [0.3.9] – 2026-12-14

### Lisatud ja täiustatud
- **Windows 10/11 tume tiitliriba, mis jääb tumedaks ka fookuseta (`src/steam_idle/app.py`):**
  - Peaaknale ja igale dialoogile (`tk.Toplevel`) lisati Windowsi natiivsed DWM-atribuudid (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`), mis kaotavad erevalge ülariba, kui aken fookuse kaotab.
- **Puhas valik ripploendites ilma kinni jääva sinise esiletõstuta (`src/steam_idle/app.py`):**
  - Elemendi `TCombobox` värvid `selectbackground` / `selectforeground` sobitati tumeda väljateemaga ja tekstivalik tühjendatakse pärast sündmust `<<ComboboxSelected>>` automaatselt igas ripploendis (saavutuste järjekord, tasuta pakettide järjestus, sätted, silumistase jne).
- **Ühe kirje käivitamine ja lunastamine paremklõpsuga kõigis 3 režiimis (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Mänguaeg:** paremklõpsake mängu → **▶ Idle seda mängu kohe** (alustab ühe mängu käitust või tõstab selle käiva mänguaja järjekorra algusesse kutsega `enqueue_games(..., front=True)`).
  - **🏆 Saavutused:** paremklõpsake mängu → **🏆 Ava selle mängu saavutused kohe** (algab kohe või tõstab mängu käiva saavutuste järjekorra algusesse).
  - **🎁 Tasuta paketid:** paremklõpsake paketti → **➕ Lunasta see pakett kohe** (leiab vajadusel SubID, lunastab otse taustal, uuendab käivat tabelit ja faili `claimed_free.json` ning äratab käiva mänguaja/saavutused).

## [0.3.8] – 2026-12-14

### Lisatud – Esimene stabiilne mitme platvormi väljalase (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 ja ARM64)
- **Täielik macOS Apple Siliconi (ARM64) ja Linuxi (x86_64 + ARM64) tugi:**
  - **Steamworksi leidmine igal platvormil (`src/steam_idle/steamworks.py`):** leiab ja kontrollib automaatselt natiivsed Steamworksi teegid, mis sobivad operatsioonisüsteemi ja protsessori arhitektuuriga — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (laskudes korralikult ka `.app` ja Unity `.bundle` puudesse) ja **Linux** ELF64 (`x86_64` ja `aarch64`) `libsteam_api.so`.
  - **Steami kaustad, seadistus ja koristamine igal platvormil (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Tuvastab Steami automaatselt **macOS-is** (`~/Library/Application Support/Steam`) ja **Linuxis** (natiivne `~/.steam/steam`, `~/.local/share/Steam`, lisaks **Flatpaki** ja **Snapi** installid).
    - Operatsioonisüsteemi natiivsed seadistuse teed (`~/Library/Application Support/Steam Idle Automation` macOS-is, `$XDG_CONFIG_HOME/steam-idle-automation` Linuxis, macOS-i `.app` kimpu arvestav `app_dir()`).
    - Steami kliendi tuvastamine igal platvormil (`pgrep`) ja korralik **Steami taaskäivitamine** macOS-is (`Steam.app`) ja Linuxis (natiivne ja Flatpak).
    - Laiendatud Chromiumi/Chrome’i/Edge’i/Brave’i/Vivaldi minibrauseri leidmine macOS-is ja Linuxis ning turvaline vananenud profiilide koristamine POSIX-is.
  - **macOS-i ja Linuxi Tkinteri kasutajaliidese viimistlus (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - macOS-i natiivne paremklõps (`<Button-2>` ja `Ctrl+Click`), sujuv kerimine macOS-i puuteplaadiga ja Linuxi X11 hiirerattaga (`<Button-4>`/`<Button-5>`) kõikjal, süsteemile sobivad fondid, PNG-aknaikoonid (`root.iconphoto`), platvormist sõltumatud `dll_missing` teated ja käivitatav lähtekoodi käivitaja `start.sh`.
- **Automaatne pakendamine mitmele platvormile ja CI neljas operatsioonisüsteemis (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Ainult standardteegil põhinev ikoonigeneraator loob failid `assets/icon.ico`, `assets/icon.png` (256×256) ja Apple’i `assets/icon.icns` (16–512 px).
  - Iga väljalase ehitab, kiirkatsetab ja avaldab nüüd **8 faili** neljas natiivses GitHub Actionsi käitajas (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` ja `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (ad hoc allkirjastatud `.app` kimp + `Applications` sümbollink + esmakäivituse juhis)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (kaasaskantav + `install.sh` / `uninstall.sh` / `.desktop`) ja `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (kaasaskantav + `install.sh` / `uninstall.sh` / `.desktop`) ja `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **Lähtekoodi ZIP ja GHCR-i pakett:** `steam-idle-automation-0.3.8.zip` ja `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Parandatud
- **Saavutuste tabel ja käivitusjärjekord klapivad nüüd 1:1 (käivitades midagi ei hüppa) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Varem näidati failis `achievements_done.json` juba salvestatud mänge, millel oli veel serveris kaitstud või DLC saavutusi (nt `244 / 1001`), enne käivitamist ikkagi kujul **`○ open`** tabeli **🏆 Saavutused** ülaosas — ja jäeti siis käivitamisel vahele, nii et kogu loend hüppas hoopis teiste mängude peale ja peatamisel jälle tagasi.
  - Need juba läbi käidud mängud saavad nüüd oma selge oleku **`✔ checked (protected)`** (`ROW_CHECKED`) otse päriselt avamata mängude all, nii et enne käivitamist näidatud avamata read klapivad funktsiooniga `select_achievement_games()` 1:1 (täpselt valitud järjekorras) ega hüppa käivitades või peatades kunagi, ja kaart **Valmis** vastab täpsele järelejäänud arvule.
- **Paremklõpsu menüü ülevaatetabelis (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Paremklõps mängul olekuga **`✔ checked (protected)`** / **`✔ done`** režiimis **🏆 Saavutused** pakub valikut **↻ Kontrolli saavutusi uuesti** (eemaldab mängu failist `achievements_done.json` ja paneb selle kohe järjekorda, kui saavutused käivad), lisaks **🌐 Ava Steami poeleht** ja **📋 Kopeeri AppID**.

## [0.3.6] – 2026-12-14

### Lisatud
- **Seatav saavutuste avamise ja ülevaate järjekord (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Uus ripploend **Järjekord** otse tabeli **🏆 Saavutused** kohal (sünkroonis kohaga **Sätted → Lisad**), salvestatud kui `achievements_order` failis `config.json`, toetab **7 järjestust**:
    - **📈 Edenemine (100%-le lähimad enne)** *(vaikimisi)*
    - **🏆 Kõige rohkem saavutusi enne (kahanev)** — mängu suurimast trofeede arvust väikseimani
    - **🏆 Kõige vähem saavutusi enne (kasvav)**
    - **🎯 Enim avamata saavutusi enne**
    - **🔤 Nimi (A → Z)** ja **🔤 Nimi (Z → A)**
    - **🎲 Juhuslik** — püsib värskendustel samana, eraldi nupp **🔀 Sega uuesti** loob klõpsuga uue juhusliku järjekorra
  - **Käiva järjekorra ümberseadmine ja täpne vastavus tabeliga:** järjekorra muutmine (või klõps nupul **🔀 Sega uuesti**) uuendab kohe ülevaatetabelit, järjekorra eelvaadet ja iga **parajasti käivat** saavutuste järjekorda (`Scheduler.reorder_pending`), ilma käivaid mänge katkestamata; äsja lunastatud või leitud mängud lähevad valitud järjekorras ise oma kohale ja ootavad read on täpses täitmise järjekorras.

## [0.3.5] – 2026-12-14

### Parandatud
- **Ebaõnnestunud juhuslikud proovid ja puhkeaja proovid lähevad kohe oma algsele kohale tagasi (kinni jäänud rohelisi ridu pole) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Varem saatsid juhuslikud proovid funktsioonis `run_deep_sanity_probe()` oleku `CLAIM_CLAIMING` (mis kinnitas paketi roheliselt loendi **🎁 Tasuta paketid** ülaossa) ega lähtestanud seda proovi ebaõnnestumisel, nii et tagasi lükatud juhuslikud proovid kuhjusid puhkeaegade kaupa jäädavalt loendi ülaossa.
  - Ebaõnnestunud juhuslikud proovid (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) ja kataloogi sügavusest võetud ebaõnnestunud puhkeaja proovid saadavad nüüd kohe `"waiting"`, mis viib iga tagasi lükatud paketi tagasi täpselt selle algsele kohale (`○ Waiting`), ilma seda üles kinnitamata.
  - Kõrvaldati tööprotsessi ja kasutajaliidese võidujooks funktsioonis `_upsert_free_row(..., update_state=False)`, nii et järjekorras ootav `CLAIM_CLAIMING` joonistamine ei saa kunagi üle kirjutada olekut, mille tööprotsess juba väärtusele `"waiting"` lähtestas, ja alles jäänud olekud `CLAIM_CHECKING` / `CLAIM_CLAIMING` puhastatakse pärast puhkeaega taaskäivitades või töövoogu peatades.
- **Selgemad olekuvärvid tasuta pakettide tabelis (`src/steam_idle/app.py`):**
  - **Soe merevaigukollane (`#f0b429`)** tähistab nüüd pooleliolevaid päringuid (`⏳ Checking…` / `▶ Adding…`), **roheline (`#a4d007`)** aga ainult pakette, mis **päriselt lisati** (`✔ Added`) — nii ei näe pooleliolevad proovid enam välja nagu lisatud paketid.

## [0.3.4] – 2026-12-14

### Täiustatud
- **Juhuslik proov kogu kataloogist 3 või enama järjestikuse blokeeritud tasuta paketi vastu (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Enne 50/h puhkeaja alustamist pärast 3 järjestikust Steami keeldumist (`HTTP 500`) proovib lunastaja nüüd kuni **2 värsket juhuslikku paketti** **kogu** järelejäänud kataloogist (iga kord täiesti uus juhuslik pakett, varem proovituid kordamata).
  - Kui juhuslik pakett õnnestub (`CLAIM_OK`), on 100% tõestatud, et Steam **pole** puhkeajas: kõik 3 järjestikust ebaõnnestumist loevad kohe oma 3× automaatse vahelejätmise piirini ja lunastamine jätkub ilma vale puhkeajata — isegi kui kataloogi alguses on järjest 3, 10 või rohkem piirkonna- või vanuselukuga paketti (ja isegi kui juhuslik proov nr 1 tabab õnnetul kombel teist blokeeritut!).
  - Ka automaatsed puhkeaja proovid valivad juhuslikult kogu ootavast kataloogist, nii et ükski kobar alguses ei saa puhkeaja lõpu varast märkamist takistada.
- **Puhtam sätete kokkuvõte failis `debug_log.py`:** `sessionid=` / `steamLoginSecure=` varjamise regulaaravaldist täpsustati, nii et puhastatud kohatäitjaid nagu `free_sessionid=<set len=24>` ei kirjutata kaks korda ümber, kuid iga päris väärtus varjatakse endiselt.

## [0.3.3] – 2026-12-14

### Lisatud
- **Käsitsi vahelejätmine paremklõpsu menüüst tasuta pakettides (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Paremklõps mis tahes real režiimis **🎁 Tasuta paketid** valib selle kohe ja avab tumeda Steami ilmega menüü kirjetega **⏭ Jäta pakett vahele** (või **↻ Tühista vahelejätmine**, kui see on juba vahele jäetud), **🌐 Ava Steami poeleht** ja **📋 Kopeeri AppID / SubID**.
  - **Töötab ka käiva puhkeaja ajal:** lõimekindel vahekiht viib käsitsi vahelejätmised otse käivasse tasuta pakettide töövoogu / puhkeaja proovide tsüklisse, nii et kinni jäänud pakett jäetakse vahele kohe järgmisel proovil, ilma peatamise või taaskäivitamiseta.
  - **Omaette kategooria „👤 Käsitsi vahele jäetud“ (`SKIP_CAT_MANUAL`):** hoitakse failis `claimed_free.json`, põhitabelis on see õigesti kujul *Käsitsi vahele jäetud* (ka pärast taaskäivitust) ning klõpsatavas üksikasjade aknas **`X skipped ↗`** on sellel oma värv ja filter (koos ühe klõpsu nupuga **↻ Proovi valituid uuesti**).

## [0.3.2] – 2026-12-14

### Täiustatud
- **Alati nähtavad, suuremad ja kontrastsed kerimisribad hiigelkataloogide jaoks (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Kerimisnupp vähemalt 10% (`MIN_THUMB_FRACTION = 0.10`):** isegi 25 000–100 000+ rea korral režiimis **🎁 Tasuta paketid** jääb lohistatav kerimisnupp korraliku suurusega (umbes 35–45 px kõrge), mitte ei kahane mikroskoopiliseks 1–2 px ribaks, ja katab kogu loendi lineaarselt reast nr 1 päris viimase reani.
  - **Püsiv, laiem (~19 px), kontrastne ilme:** terassinine nupp (`#5a84ab` 3 haarderibaga, hiire all või lohistades heledam `#7cc7f4` / `#66c0f4`) tumedal rajal `#12161d` — ei sula kunagi paneeli sisse ega peida end ise.
  - **Kõikjal lõikamiskindel paigutus:** püstised kerimisribad paigutatakse enne (`side="right"`) elemendis `VirtualTable`, sätetes, vahele jäetute aknas ja järjekorra akendes ning logi vahekaardi natiivne, end peitev `ScrolledText` kerimisriba asendati sama püsiva ribaga `ttk.Scrollbar`.

## [0.3.1] – 2026-12-14

### Lisatud
- **Lunastamatud / piirkonnalukuga tasuta paketid jäetakse pärast 3 kinnitatud keeldumist automaatselt vahele (`src/steam_idle/freepackages.py`):**
  - Kui üksik tasuta pakett ebaõnnestub Steami veaga (nt `HTTP 500` piirkonnapiirangu, vanuseluku või katkise litsentsi tõttu) **3 korda** (seatav väljal `Auto-skip after failures`, `0 = off`, jaotises **Sätted → Tasuta paketid**), jäetakse see automaatselt vahele ja salvestatakse faili `claimed_free.json`, nii et see ei ummista enam järjekorra algust.
  - **100% puhkeajakindel:** keeldumisi loetakse **ainult** siis, kui sama käituse hilisem lunastamine õnnestub (`CLAIM_OK`), mis tõestab, et Steam pole 50/h puhkeajas — päris puhkeajal koos tagasi lükatud häid pakette ei jäeta kunagi valesti vahele. Üksikute ebaõnnestumiste kordused põimitakse turvaliselt töötavate pakettide vahele ja puhkeaja proovid liiguvad varem ebaõnnestunutest edasi, nii et ükski katkine pakett ei saa puhkeaja lõpu varast märkamist takistada.
- **Klõpsatav „Vahele jäetud ↗“ üksikasjade aken kaardi „Lisatud“ all (`src/steam_idle/app.py`):**
  - Klõps tekstil **`X skipped ↗`** otse kaardi **Lisatud** all režiimis **🎁 Tasuta paketid** avab otsitava ja kategooriate järgi filtreeritava ülevaate, kus on **iga** vahele jäetud pakett koos AppID/SubID, kategooria (**✖ Tagasi lükatud (3×)**, **🔒 Vajab põhimängu**, **– Tasuta SubID-d pole**, **● Juba olemas**), täpse põhjuse ja ajaga.
  - Kaasas on **topeltklõps / `Enter`** paketi Steami poelehe avamiseks ja ühe klõpsu nupud **↻ Proovi valituid uuesti** ja **↻ Proovi kõiki tagasi lükatuid uuesti**.

## [0.3.0] – 2026-12-14

### Lisatud
- **Seatav pidev silumislogi (`src/steam_idle/debug_log.py`):**
  - **Kolm logitaset**, valitavad jaotises **Sätted → Lisad** ja otse vahekaardi **📜 Logi** tööriistaribal (mõjub kohe ja salvestub faili `config.json`):
    - **Väljas (`off`):** kettale ei kirjutata üldse midagi (logifaili ei looda).
    - **Ainult tähtis (`important`, vaikimisi):** paneb kirja seansi alguse/lõpu, sätete ja salvestusruumi muudatused, teegi laadimised, käivitamised/peatamised/ooterežiimi/kokkuvõtted, hoiatused, vead ja püüdmata erandid.
    - **Kõik (`all`):** täielik diagnostikajälg igast allsüsteemist (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` CDP, `free` poe HTTP/kordused/429/SubID/lunastamise/puhkeaja proovid, `cleanup`, `crash`/`tk` erandikonksud).
  - **Üks pidev fail tühjade ridadega seansside vahel:** kogu logi lisatakse pidevalt faili `steam_idle.log` (taaskäivitusel ei kirjutata kunagi üle); iga uus käivitamine lisab **3 tühja rida** ja selge seansipäise (versioon, PID, operatsioonisüsteem, Python, tase, andmekaust).
  - **Saladuste automaatne varjamine:** Steam Web API võtmed, `sessionid`, `steamLoginSecure` ja Steami tokenid varjatakse alati (`<REDACTED>`), enne kui need kettale kirjutatakse või kasutajaliideses näidatakse.
  - **Täiustatud 📜 Logi vahekaardi tööriistariba:** reaalajas tasemelüliti, valikuline märkeruut **Näita siin silumise üksikasju** (`[DEBUG/...]` jälgede vaatamiseks aknas), reaalajas failitee ja suurus ning ühe klõpsu nupud **📄 Ava logifail**, **📂 Ava kaust**, **🧹 Tühjenda aken** ja **🗑 Tühjenda fail**.

## [0.2.9] – 2026-12-14

### Parandatud
- **Minibrauseri sisselogimisküpsiste kättesaamine Windows 11 Microsoft Edge’iga (`src/steam_idle/steam_login.py`):**
  - Windows 11-s käivitas Edge’i ühilduvuskihi taaskäivitaja alamprotsessi (`--edge-skip-compat-layer-relaunch`) ja lõpetas esialgse käivitaja PID-i umbes 0,3 s pärast, mistõttu `capture_steam_login()` teatas katkestamisest, kuigi sisselogimisaken oli veel lahti, ega saanud küpsiseid pärast sisselogimist kunagi kätte.
  - Nüüd antakse kaasa `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` ja `--no-service-autorun`, minibrauseri elusolekut jälgitakse CDP kaudu (`/json/list` ja WebSocket), mitte ei usaldata käivitaja PID-i, eraldatud eksemplar suletakse korralikult CDP käsuga `Browser.close` (orbprotsesse ei jää ja küpsised kirjutatakse puhtalt välja), enne käivitamist eemaldatakse vananenud `steam_login_profile` lukk ja lehe `/account/licenses/` asemel avatakse enne automaatset sulgemist tavaline Steami poe avaleht.

## [0.2.8] – 2026-12-14

### Lisatud
- **Sisseehitatud Steami minibrauseri sisselogimine ja automaatne 24 h seansi uuendamine (`src/steam_idle/steam_login.py`):**
  - **Ühe klõpsu nupp `🌐 Steam Login`** otse režiimis **🎁 Tasuta paketid** ja jaotises **Sätted → Tasuta paketid** – enam pole vaja `sessionid` ja `steamLoginSecure` väärtusi brauseri arendaja tööriistadest (F12) käsitsi välja kaevata!
  - Avab puhta raamideta minibrauseri akna (Windowsis olemasoleva Microsoft Edge’iga või Chrome’i/Brave’iga) otse Valve’i ametlikul lehel `store.steampowered.com/login/` eraldatud profiiliga (`Documents\Steam Idle Automation\steam_login_profile`). Töötab parooli, Steam Guardi ja Steami mobiilirakenduse QR-koodiga; võtab ja kontrollib mõlemad küpsised automaatselt ainult kohaliku CDP kaudu ning sulgeb minibrauseri ise.
  - **Automaatne öine 24-tunniste küpsiste uuendamine:** kui märgite minibrauseris üks kord Steami kasti *"Remember me"*, uuendab tasuta pakettide töövoog aegunud 24-tunnised `steamLoginSecure` tokenid vaikselt taustal (`--headless=new`) ja käib katkestuseta ööpäev läbi. Sätetes on nupp **✖ Kustuta sisselogimisprofiil**, millega saab igal ajal puhtalt välja logida.

## [0.2.7] – 2026-12-14

### Lisatud
- **Kogu rea esiletõst ja topeltklõps Steami poe avamiseks kõigis ülevaatetabelites (`VirtualTable`):**
  - Klõps mis tahes real režiimis **🎁 Tasuta paketid**, **⏱ Mänguaeg** või **🏆 Saavutused** tõstab esile kogu rea vasakult paremale (`#2e5c8a`) ja hoiab valiku täpselt selle mängu küljes ka kerides või reaalajas ümber järjestades.
  - Topeltklõps real (või `Enter`) avab mängu või paketi Steami poelehe otse teie brauseris (`store.steampowered.com/app/<appid>/` või `/sub/<subid>/`).

### Parandatud
- **Tööprotsessi krahh `UnicodeEncodeError: 'charmap'` pakitud `.exe`-s (`entry.py` ja `worker.py`):** voogudel `stdout`/`stderr` on nüüd kohustuslik UTF-8 valikuga `errors="replace"`, funktsioonile `say()` lisati UTF-8 puhvri varuvariant ja `--worker` käivitumine on kaitstud, nii et mitteladina tähtede või emojidega saavutuste nimed ei kutsu enam kunagi välja PyInstalleri veaakent.
- **Tasuta pakettide kataloog on täielikult 100% kaetud (`29,082 / 29,082`, mitte `20,704 / 29,082`):** kogu kataloogi lehitsemine asjakohasuse / enim saavutuste otsingutes läks üle Valve’i kindlale järjestusele `Released_DESC` (mis kaotab umbes 15–35% lehtedevahelisi kordusi Steami muutlikust asjakohasuse indeksist) ning poolikud vanad vahemälu kirjed täiendatakse automaatselt, hoides alles kõik salvestatud saavutuste arvud.
- **Steami seansi öine aegumine ei blokeeri enam ja `sessionid` uueneb ise:** enne peatumist veaga `CLAIM_AUTH_ERROR` kontrollib `claim_free_license` nüüd üks kord uuesti funktsiooniga `verify_session()`, et uuendada vahetunud `sessionid` küpsiseid või välistada mööduvad tõrked; kui küpsised öösel päriselt aeguvad (Steami piir umbes 24 h), näitavad tasuta paketid hoiatust otse reas/märgil, mitte ei külmuta kasutajaliidest hüpikaknaga, ning mänguaeg ja saavutused käivad edasi.

## [0.2.6] – 2026-12-14

### Parandatud
- **Tasuta pakettide otsing ei peatu enam mõne tuhande kirje järel (`src/steam_idle/freepackages.py`):**
  - **Kannatlik jätkamine pärast `HTTP 429` koos käiva pöördloendusega:** Valve’i poeotsing piirab kiireid päringuid umbes 20–30 lehe järel 1–3 minutiks (varem ületas see 30 s ooteaja ülempiiri ja katkestas otsingu). Otsing salvestab nüüd kohe vahemälu, kohandab lehtede tempot (aluseks `0.4 s`, pärast 429 vastuseid leebelt aeglasem), ootab Valve’i piirangu ise ära (`15 s → 30 s → 60 s …`) käiva pöördloendusega olekus ja jätkab sujuvalt, kuni 100% on käes (või käsitsi pausini).
  - **Taastumine mööduvatest võrguvigadest, `IncompleteRead` veast ja tühjadest lehtedest kataloogi keskel:** nüüd püütakse kinni `http.client.HTTPException` (nt `IncompleteRead`), `5xx` / ajalõpu / poolikute JSON-vastuste korral proovitakse automaatselt uuesti, kataloogi keskel saadud tühje lehti proovitakse uuesti, mitte ei loeta otsingut valesti enneaegu lõppenuks, ja kasutajaliidese tööprotsess püüab kinni iga ootamatu otsinguvea, nii et otsingud ei lõpe kunagi vaikselt.

## [0.2.5] – 2026-12-14

### Lisatud
- **Automaatne värskendus käivitamisel ja käigu ajal + ooterežiim uute mängude jaoks:**
  - **Värske teek käivitamisel:** klõps nupul **▶ Käivita** režiimis **⏱ Mänguaeg** või **🏆 Saavutused** toob nüüd alati enne teie uusima Steami teegi (saavutuste puhul koos ajakohase edenemisega), nii et äsja lisatud mängud on kohe kaasas.
  - **Automaatne värskendus käigu ajal (`auto_refresh_minutes`, vaikimisi `3 min`, `0 = off`):** kuni mänguaeg või saavutused käivad või on ooterežiimis, värskendatakse teeki taustal automaatselt (muudatused liidetakse turvaliselt, nii et edenemist ei loeta kaks korda ja see ei võbele tagasi) ning äsja leitud mängud lähevad kohe käivate plaanurite järjekorda.
  - **Tasuta paketid äratavad kohe:** kui **🎁 Tasuta paketid** lunastab uusi mänge, äratab kogutud taustavärskendus automaatselt režiimid **🏆 Saavutused** ja **⏱ Mänguaeg**, nii et uued mängud avatakse ja idletakse sujuvalt.
  - **Ooterežiim (`watch_for_new_games`, vaikimisi sees):** kui mänguaeg või saavutused on kõik tegemata mängud lõpetanud (või algab 0 tegemata mänguga), jääb see valvesse olekus **⏸ Ooterežiim** (merevaigukollane silt päises + käiv pöördloendus järgmise kontrollini) ja ootab uusi mänge, kuni klõpsate ise **■ Peata**. **Laadi uuesti** töötab nüüd ka käituse ja ooterežiimi ajal.

## [0.2.4] – 2026-12-14

### Lisatud
- **Virtualiseeritud tabelid kogu kataloogile (`src/steam_idle/virtual_table.py`) – KÕIK paketid keritavad kiirusega 60 kaadrit sekundis:**
  - **🎁 Tasuta paketid:** vana 450 rea näitamispiir (piirid `active`/`pending`/`done`) on täielikult eemaldatud. Iga laaditud ja imporditud pakett (10 000–66 000+ kirjet) on nüüd keritavas loendis – järjekorras aktiivne → kõik tegemata/ootel → kõik lisatud/vahele jäetud → kõik juba olemas – uue kohaveeruga **`#`** ja nähtava vahemiku näidikuga (`Rows 1–18 of 66,122`).
  - **⏱ Mänguaeg ja 🏆 Saavutused:** ka teegi ülevaatetabel kasutab nüüd elementi `VirtualTable`, nii et 10 000+ nimetusega teegid püsivad sujuvad.
  - **Kiire vahemällu pandud omamise kontroll:** kohaliku Steami faili `packageinfo.vdf` omamise päringud on vahemälus (30 s, teegi uuesti laadimisel tühistatakse), nii et 66 000+ paketi voogamine ei peata kunagi kasutajaliidese lõime.

## [0.2.3] – 2026-12-14

### Lisatud
- **Kohanev ajahinnang kõigis 3 režiimis (`src/steam_idle/eta.py` + püsiv `eta_stats.json`):**
  - **⏱ Mänguaeg:** näitab järelejäänud aega ja oodatavat lõpuaega (`Today HH:MM`, `Tomorrow HH:MM`, nädalapäev või kuupäev) nii enne kui ka käigu ajal, arvestades ühist 32 kohta ja mõõdetud tööprotsesside lisakulu (või `∞` lõputus režiimis).
  - **🏆 Saavutused:** kasutab teadaolevat avamata saavutuste arvu mängu kohta + seatud vahet + õpitud Steami kliendi lisaaega mängu kohta ning näitab hinnangulist kestust, lõpuaega, mänge tunnis ja täpsusastet (`rough` → `learning` → `precise`).
  - **🎁 Tasuta paketid:** omaette kaart **Lõpuni (kõik tegemata)** kohese ligikaudse hinnanguga alguses, kaitsega alguse kiirenduse eest esimesel 90 sekundil 50/h aknast ning empiirilise Bayesi rütmi koondumisega üle tundide ja mitmepäevaste käituste, salvestatud faili `Documents\Steam Idle Automation\eta_stats.json` (nii et pärast 2+ päeva käimist peegeldab hinnang teie täpset pikaajalist rütmi ka üle taaskäivituste), lisaks käiv **otsingu lõpuaeg** `⚡ Load ALL` ajal.

## [0.2.2] – 2026-12-13

### Lisatud
- **Steami ühised 32 kohta (`SteamSlotPool`) ja täiesti sõltumatu käivitamine / peatamine:**
  - **⏱ Mänguaega**, **🏆 Saavutusi** ja **🎁 Tasuta pakette** saab nüüd käivitada ja peatada täiesti sõltumatult – ühe peatamine ei peata enam teisi ning mänguaeg ja saavutused võivad käia korraga, jagades Valve’i kindlat 32 protsessi piiri ilma AppID-de kokkupõrgeteta.
  - Käiv **32 koha hoiatus** sätetes ja ülemises päisesildis, kui koondarv jõuab väärtuseni `32 / 32` (nt `31 Playtime + 1 Achievements`): iga järgmine Steamis käivitatud päris mäng mänguaega ei kogu.
- **Piiramatud tunnid läbikäigu kohta (`hours_per_game = 0`) ja lõputu režiim:**
  - Kui **Tunde läbikäigu kohta kõige rohkem** on `0`, pole läbikäigul piiri ja kehtib ainult **Sihtmänguaeg** (iga mäng käib otse sihini + 6 min).
  - Kui nii **Tunde läbikäigu kohta kõige rohkem** kui ka **Sihtmänguaeg** on `0`, idletakse lõputult (`∞`) kuni peatamiseni; sätetes hoiatab selge märkus, et mängud siis ise ei vahetu.
- **Laadi KÕIK tasuta paketid reaalajas + püsiv vahemälu kettal (`Documents\Steam Idle Automation\free_cache.json`):**
  - Voogab **kõik** sobivad tasuta paketid (250 kirje piiri pole!) 100-kaupa lehtedena koos saavutuste laadimisega, järjestab neid otse tabelis kahanevalt, kui saabub rohkemate saavutustega nimetusi, täitub vahemälust kohe pärast taaskäivitust või filtri vahetust ning toetab pausi ja jätkamist (`⚡ Load ALL` / `🔄 Rescan`).
  - Lunastamine käib nüüd pidevalt (vaikimisi `free_batch_size = 0`) otse reaalajas järjestatud kataloogist, kuni uued lehed sisse voogavad, ja `Batch x/50` asemel on üldine edenemisriba kõigi sobivate pakettide kohta.

### Muudetud
- **Vana saavutuste avamise märkeruut eemaldati jaotisest Sätted → Lisad:** mänguaja idlemine ja saavutuste avamine on nüüd oma ülevaatevaadetega 100% puhtalt lahutatud.

## [0.2.1] – 2026-12-13

### Lisatud
- **Automaatne puhkeaja proov (`free_cooldown_probe_enabled`, vaikimisi iga 60 s järel):**
  - Seatav jaotises **Sätted → 🎁 Tasuta paketid – automaatne töövoog ja puhkeaeg**: proovib Valve’i libiseva 50/h puhkeaja ajal iga N sekundi järel (vaikimisi 60 s) esimest tagasi lükatud paketti. Kui kohti vabaneb varem (nt kui lisasite pakette varem brauseris või SteamDB-s), jätkub lunastamine kohe, ootamata täis 61 minutit.
- **Kadudeta jätkamine algusest pärast puhkeaega (`probe_cooldown_ready` ja `rejected_items`):**
  - Iga pakett, mis lükati tagasi puhkeajal või vahetult enne seda (kas selge piirangu või järjestikuste HTTP 500 keeldumistega), jääb alles ja seda proovitakse pärast puhkeaja lõppu uuesti indeksist 0 kahanevas saavutuste järjekorras – ükski mäng ei jää maha.

### Muudetud
- **🎁 Tasuta paketid kolisid ülevaatesse 3. alamvaatena (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Puhtam ülemine navigeerimine (`Overview`, `Settings`, `Log`) ning sale ja kompaktne tasuta pakettide ülevaate- ja otsinguosa, mis jätab kõige rohkem ruumi 6 veeruga tabelile.
- **Veebiseansi ja automaatse töövoo sätted kolisid sätetesse:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, küpsiste salvestamine, partii/puhkeaja/vahe piirid, automaatse proovi vahe ja töövoo etapid on nüüd korralikult jaotises **Sätted**, ühe klõpsuga kättesaadavad nupust **⚙ Seanss ja töövoog**.

## [0.2.0] – 2026-12-13

### Lisatud
- **Üksikasjalik reaalajas ülevaade vahekaardil 🎁 Tasuta paketid:**
  - Täielik 6 veeruga värvikoodidega ülevaatetabel (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`), mis uueneb kohapeal (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`), partii edenemisriba ja hästi nähtava puhkeaja pöördloenduse ribaga.
- **🏆 Järjestus „enim saavutusi enne“ (`achievements_desc`, saavutuste valmis otsingute vaikeväärtus):**
  - Toob umbes 2 sekundiga puuduvate tasuta pakettide täpsed saavutuste arvud (`IPlayerService/GetTopAchievementsForGames/v1` 100-kaupa API võtmega või paralleelselt avalik `GetGlobalAchievementPercentagesForApp/v2` ilma võtmeta) ja järjestab kandidaadid rangelt kahanevalt, nii et enim saavutustega mängud lunastatakse enne.
- **Nupp ✔ Kontrolli seanssi ja automaatne kontroll käivitamisel (`verify_session`):** kontrollib teie `sessionid` + `steamLoginSecure` küpsiseid lehel `store.steampowered.com/account/licenses/`, näitab sisse logitud konto nime ja uuendab `g_sessionID` väärtust automaatselt.

### Parandatud
- **Seanss CookieJariga (parandab 302 ümbersuunamiste ringi, mille tõttu kõik poelehed vahele jäeti):** `SteamWebSession` kasutab nüüd päris `http.cookiejar.CookieJar` objekti, nii et Steami `Set-Cookie` ümbersuunamised õnnestuvad ja iga sisselogituna avatud tasuta mängu poeleht annab oma täpse `AddFreeLicense(subid)`.
- **Steami 50/h puhkeaja täpne tuvastus:** tunneb puhkeajana ära HTTP 429, JSON-i `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, inglis- ja saksakeelsed piiranguteated ning 3 järjestikust keeldumist (nt HTTP 500) – ega mata piiratud või veaga kirjeid kunagi jäädavalt faili `claimed_free.json`.

## [0.1.9] – 2026-12-13

### Lisatud
- **Vahekaart 🎁 Tasuta paketid ja automaatne töövoog (käib pidevalt taustal – ei jää kunagi pausile nagu brauseri vahekaart):**
  - **Steami poe tasuta pakettide üksikasjalik otsing ja filtrid:**
    - Ühe klõpsu valmis otsingud: **📦 KÕIK paketid** (~66 tuhat+), **🎮 Kõik peale demode** (~29 tuhat+), **🏆 Demodeta + saavutused** (~10 tuhat+) ja **🎯 Mängud + saavutused** (~7,6 tuhat+).
    - Täpsed liigi märkeruudud (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), omaduste filtrid (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), valikuline otsing märksõna järgi, järjestus (`Relevance`, `Newest first`, `Best rated`) ja reaalajas eelvaatetabel.
  - **SteamDB / SubID import:** kleepige SubID-d või skript lehelt `https://steamdb.info/freepackages/` – SubID-d võetakse puhtalt välja ja juba olemasolevad paketid jäetakse vahele otse faili `appcache/packageinfo.vdf` järgi (<10 ms).
  - **Piirangut arvestav `AddFreeLicense` lunastaja:** järgib Valve’i piiri 50 tasuta paketti tunnis, seatavad on partii suurus (vaikimisi 45), puhkeaeg (vaikimisi 61 min) ja päringute vahe, lisaks HTTP 429 käsitlus ja salvestamine faili `claimed_free.json`.
  - **Automaatne töövoog algusest lõpuni:** ühendab sujuvalt **1. Tasuta pakettide lisamine → 2. Teegi uuesti laadimine → 3. Saavutuste avamine → 4. Mänguaja idlemine** ning valikulise **pideva ringi**, mis ootab tunnise puhkeaja taustal ära ja võtab ise järgmise partii.
  - **Privaatsust hoidev Steami veebiseanss:** `sessionid` ja `steamLoginSecure` püsivad vaikimisi ainult muutmälus (neid ei logita kunagi ega kirjutata faili `config.json`, kui kasutaja küpsiste salvestamist ise sisse ei lülita).

## [0.1.8] – 2026-12-13

### Lisatud
- **Steami jääkide automaatne koristamine (`cleanup_steam_leftovers`, vaikimisi sees):**
  - Kui tööprotsess lõpetab **installimata** mängu (üheski Steami teegis pole faili `appmanifest_<appid>.acf`), koristab rakendus automaatselt tühja kausta `steamapps/shadercache/<appid>` (0 faili) ja Steami loodud orvuks jäänud registrivõtme `HKCU\Software\Valve\Steam\Apps\<appid>` – päriselt installitud mänge ja täis vahemälusid ei puudutata kunagi.
- **Ühe klõpsu Steami hooldusnupud sätetes:**
  - **🧹 Korista kohe Steami jäägid** koristab kõigist Steami teekidest varem kogunenud tühjad varjutajate vahemälu kaustad ja orvuks jäänud registrivõtmed.
  - **🔄 Taaskäivita Steam** taaskäivitab Steami kliendi korralikult (`steam.exe -shutdown` → uus käivitus ilma välja logimata), et kohe kaotada Steami mälus püsiv „installitud“ näit.
- Selge nõuanne (ülevaates, sätetes ja pärast käitust logis), et installimata mängud, mida Steam ajutiselt „installituna“ näitab, võtavad kettal 0 baiti ja lähtestuvad Steami taaskäivitamisel kohe.

### Muudetud
- Tööprotsessid ei sea enam väärtust `SteamOverlayGameId`, nii et Steami mänguülekate ei haagi end asjatult nähtamatu taustaprotsessi külge.

## [0.1.7] – 2026-12-13

### Lisatud
- **Valikuline API võti ja SteamID64 (töötab kohe ilma seadistamata):**
  - Kui Steam Web API võtit pole sisestatud, tuvastab rakendus aktiivse Steami konto ise failist `config/loginusers.vdf` (varuks `userdata/`), laadib kogu teegi otse kohaliku Steami kliendi vahemälust ja loeb kohalikud saavutuste arvud failidest `appcache/stats/*.bin` kiire vahelejätva lugejaga (<1 s sadade mängude kohta).
  - Kui API võti on seatud, jääb see aktiivseks **hübriidrežiimis** (Steam Web API + kohalik vahemälu): täielikud pilve mänguajad kõigist seadmetest ja 100% täielikud saavutuste arvud kohe alguses.
- Reaalajas näidik **Aktiivne režiim** ja võrdlusaken **ℹ️ Plussid ja miinused** jaotises **Sätted → Steami konto (valikuline)**, lisaks üksikasjalik võrdlustabel failis `README.md`.

### Muudetud
- Esimene käivitamine ei ava enam ilma API võtmeta sunniviisiliselt sätete vahekaarti – teek laaditakse kohe kohalikust Steami kliendist.

## [0.1.6] – 2026-12-13

### Lisatud
- Saavutuste režiimil on eraldi säte **Mänge korraga (1–32)** (`achievements_max_parallel`, vaikimisi: **1**), täiesti sõltumatu mänguaja idlemise samaaegsete mängude piirist.
- Tempo eelvaade, kinnitusaken ja kaart **Mis käib** (`0 / 1` saavutuste, `0 / 30` mänguaja vaates) arvestavad nüüd saavutuste oma samaaegsuse piiri.

## [0.1.5] – 2026-12-13

### Parandatud
- Klõps nupul **Käivita** ülevaates **🏆 Saavutused** käivitab nüüd otse saavutuste režiimi (mitte ei lülitu tagasi mänguajale) ja nupu tekst kohandub ise (**▶ Käivita (mänguaeg)** / **▶ Käivita (saavutused)**).
- Jaotisse **Sätted → Saavutuste tempo** lisati lihtsas keeles reaalajas eelvaade, nii et `Max. per game (0 = all)` ja `Delay (sec.)` erinevus on kohe selge.
- Mänguaja idlemine koos saavutustega jätab nüüd vahele statistika küsimise mängudelt, kus avamata saavutusi pole, ja serveris kaitstud saavutused ei hoia mänge enam igavesti lõpetamata.

## [0.1.4] – 2026-12-13

### Lisatud
- Täielik **saavutuste ülevaade** mänguaja ülevaate kõrval, vahetatav otse ülevaate vahekaardil (**⏱ Mänguaeg** | **🏆 Saavutused**):
  - Näitab iga teie teegi nimetust – enne käivad mängud, siis avamata saavutustega mängud (100%-le lähimad enne), lõpetatud mängud (100%), saavutusteta, välistatud ja filtreeritud nimetused – koos näiduga `unlocked / total`, mängu edenemisriba ja olekuga.
  - Saavutuste üldine edenemisriba kõigi arvestatud saavutustega mängude kohta näitab nii lõpetatud mänge kui ka saavutuste koguarvu `unlocked / total`.
  - Saavutuste arvud laaditakse kogu teegile automaatselt taustal Steami koond-API kaudu (`IPlayerService/GetTopAchievementsForGames/v1/`), lisaks uuenevad tabel ja edenemine reaalajas iga avatud saavutusega.
- **Näita loendit** kohandub nüüd aktiivse ülevaatega (näitab kas mänguaja järjekorda või avamata saavutustega mänge koos järelejäänud arvuga).

### Muudetud
- **🏆 Ainult saavutused** jätab automaatselt vahele mängud, millel on juba 100% saavutusi (ja 0 saavutusega mängud), käivitamata asjatuid tööprotsesse, eelistab 100%-le lähimaid mänge ja lülitab ülevaate vaatele **🏆 Saavutused**.

## [0.1.3] – 2026-12-13

### Lisatud
- Saavutuste tempo sätted (nii **ainult saavutuste** kui ka mänguaja idlemise jaoks):
  - **Kõige rohkem mängu kohta** (`--achievements-max`, `0 = all`): piirab, mitu saavutust ühes käituses mängu kohta avatakse. Lukus saavutustega mänge ei märgita failis `achievements_done.json` lõpetatuks, nii et järgmine käitus jätkab puhtalt.
  - **Vahe (s)** (`--achievements-delay`, `0 = instant`): ootab iga avatud saavutuse vahel seatud arvu sekundeid ja kutsub pärast iga avamist välja `StoreStats()`, nii et Steam paneb kirja eri ajad, peatamine aga mõjub endiselt kohe.
- Sätetes valitav ühine **Andmekaust** (vaikimisi: `Documents\Steam Idle Automation` – ühine installiprogrammile, kaasaskantavale `.exe`-le ja lähtekoodist käivitamisele), vahetatav **dokumentide (ühine)**, **Programmi kõrval (kaasaskantav)**, **AppData** ja **Oma kaust…** vahel, nuppudega **Sirvi…** ja **Ava**. Olemasolevad failid `config.json` / `done.json` / `achievements_done.json` imporditakse esimesel käivitamisel automaatselt, originaale kustutamata.

### Muudetud
- Sätete vahekaart on nüüd keritav, nii et salvestamine ja lähtestamine jäävad kättesaadavaks ka väiksemal ekraanil või suure Windowsi DPI-skaleerimisega.

## [0.1.2] – 2026-12-13

### Parandatud
- Saavutused töötavad nüüd ka SDK 1.35–1.49 `steam_api64.dll` koopiatega, mis ei ekspordi nimesid `SteamAPI_SteamUserStats_v011` ega `SteamUserStats()`: ümbris saab `ISteamUserStats` liidese nüüd ahela `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats` kaudu, kasutades täpselt DLL-i eksportidest tuvastatud ABI versiooni (mis välistab vtable’i lahknevused).
- `load_stats()` ootab nüüd, kuni kasutaja saavutuste olek on Steamist päriselt kohal (mitte ainult skeemi arv), proovib vajadusel pärast tagasikutsete töötlemist `StoreStats()` üks kord uuesti ja jätab automaatsel DLL-i otsimisel vahele iidsed enne 1.24 DLL-id, millel pole lihtsaid saavutuste eksporte.

## [0.1.1] – 2026-12-13

### Parandatud
- Windowsi väljalaske töövoog teeb käivitatavate failide kiirkatsed nüüd käsuga `python packaging/build.py --smoke-test` (`subprocess.run`), mitte PowerShelliga, nii et kaasaskantav `.exe` ja Setupi `.exe` laaditakse GitHubi väljalasetesse kindlalt üles.

## [0.1.0] – 2026-12-13

### Lisatud
- Kohaliku Steami kliendi teegilugeja (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` ja `userdata/<id>/config/localconfig.vdf`): leiab tasuta litsentsid, vähe mängitud või mängimata mängud ning rakendused ja tööriistad, mille Steam Web API välja jätab, koos nende tegeliku kohaliku mänguaja ja saavutuste märgetega.
- Kasutusvalmis Windowsi programmid – Pythonit pole vaja installida:
  - **Kaasaskantav** (`SteamIdleAutomation-v0.1.0-portable.exe`): üks iseseisev `.exe`, mis hoiab sätteid, edenemist ja logisid enda kõrval.
  - **Installiprogramm** (`SteamIdleAutomation-v0.1.0-setup.exe`): Inno Setupi installiprogramm menüü Start kirje, valikulise töölaua otsetee, desinstallija ja puhta kasutajaandmete kaustaga `%APPDATA%\Steam Idle Automation`.
- `steam_api64.dll` leitakse automaatselt teie installitud Steami mängudest (eelistatud on uuem 64-bitine, saavutusi toetav DLL; käsitsi programmi kõrvale pandud DLL on endiselt eesõigusega).
- Rakenduse ikoon (`assets/icon.ico`), kohalik ehitusskript (`packaging/build.py`) ja Windowsi väljalasete automaatne ehitamine GitHub Actionsis.

### Muudetud
- Pakitud programmid käivitavad tööprotsesse käsuga `--worker`, mitte `python -m steam_idle.worker`.
- Teegi kokkuvõte logis loeb nüüd kõiki kohalikult leitud rakendusi ja tööriistu, mitte ainult installituid.

## [0.0.9] – 2026-12-13

### Lisatud
- Rohkem allikaid: tasuta litsentsid (`include_free_sub`), nimetused, mida Valve pole veel üle vaadanud, iga mis tahes Steami teegi kausta installitud rakendus/tööriist/tarkvara ja teie enda AppID-d.
- Filtrid ülevaates: mängud, tasuta, rakendused ja tööriistad, oma AppID-d ning otsing nime järgi. Idletakse ainult filtreid läbivaid nimetusi.
- Nupp 🔄 Laadi uuesti; teek laaditakse akna avanemisel automaatselt.

### Muudetud
- Ülevaade näitab alati kogu teeki: liik, tunnid (mängitud / siht), edenemine protsentides ja olek (käib, ootel, tegemata, valmis, välistatud, välja filtreeritud) iga nimetuse kohta. Käivad nimetused on eespool.
- Üldine edenemisriba katab nüüd kogu teegi (välistatud ja filtreeritud nimetused ei loe).

### Parandatud
- Teegi laadimise veateade võis näitamise asemel akna kokku jooksutada.

## [0.0.8] – 2026-12-13

### Lisatud
- Nupp „🏆 Ainult saavutused“: avab iga mängu kõik saavutused, kui neid on, ilma mänguaega idlemata. Iga mäng on lahti ainult mõne sekundi, korraga kuni seatud arv. Välistusloend kehtib endiselt; saavutusteta mängud jäetakse vahele.
- Eraldi edenemisfail `achievements_done.json`; lõpetatute loend näitab mängu kaupa avatud saavutusi ja logi käituse kogusummat.
- Tööprotsessi valik `--achievements-only`.

## [0.0.7] – 2026-12-13

### Muudetud
- Varasem mängude vahelejätmise piir on nüüd **sihtmänguaeg**: iga mäng käib ainult, kuni see on sihist veidi üle (+6 minutit varu), nt mängitud 12,5 h ja siht 13 h → käib 0,6 h. „Tunde mängu kohta“ on nüüd ühe käituse ülempiir.
- Järjekord algab sihile lähimatest mängudest. Loendivaade näitab, kui kaua iga mäng käib, ja järelejäänud aja hinnang kasutab iga mängu oma käimisaega.
- Mängu, mille ülempiir katkestas, ei märgita valmiks, nii et järgmine käitus jätkab seda.

## [0.0.6] – 2026-12-13

### Lisatud
- Reaalajas ülevaade: käivate mängude tabel oleku, käidud aja, järelejäänud aja ja edenemisribaga; kaardid käivate, ootavate ja valmis mängude ning järelejäänud koguaja jaoks; üldine edenemisriba; loendid järgmiste ja selles käituses lõpetatud mängudega.
- Nüüdisaegne tume kujundus vahekaartidega (Ülevaade, Sätted, Logi).

### Muudetud
- Sätted on rühmitatud ja selgitatud; proovi AppID väljal on selgelt kirjas, et see on ainult proovinupu jaoks, ja ülevaade ütleb, et käivitamine laadib kogu teegi automaatselt.

## [0.0.5] – 2026-12-13

### Lisatud
- Graafiline kasutajaliides (`start.bat`): väljad API võtme (peidetud), SteamID64, tundide mängu kohta, samaaegsete mängude, mänguaja piiri, välistusloendi, saavutuste ja keele jaoks; nupud proovimiseks, loendi näitamiseks, käivitamiseks, peatamiseks ja valmis loendi lähtestamiseks; reaalajas logi ja olekurida.
- Teegi laadimine päringuga `IPlayerService/GetOwnedGames` koos mängitud tasuta mängudega, selged teated vale võtme või privaatse profiili korral.
- Järjekord kuni 32 samaaegse mänguga, mis jätab vahele valmis, välistatud ja kaua mängitud mängud; edenemine salvestatakse faili `done.json`, sätted faili `config.json`.
- Hinnanguline kogukestus loendivaates.
- Kõik mängud suletakse peatamisel ja akna sulgemisel puhtalt.
- Logifailid `steam_idle.log` (kasutajaliides) ja `test_worker.log` (prooviskript).

## [0.0.4] – 2026-12-13

### Lisatud
- Taustal töötav tööprotsess `steam_idle.worker`: registreerib end Steamis `steam_api64.dll` kaudu (ctypes) mängu AppID-ga, käib seatud aja ja sulgub puhtalt.
- Eri SDK versioonide tugi (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 ja vana juurdepääsuviis; valikuline `RequestCurrentStats`).
- Kõigi saavutuste valikuline avamine (`--achievements`, vaikimisi väljas).
- Peatamine peatamisfaili, emaprotsessi valvuri või klahvidega Ctrl+C.
- `test_worker.bat`: topeltklõpsuga proov AppID-ga 480 (Spacewar) 2 minutiks.
- Automaattestid jäljendatud Steami teekidega ja testide töövoog.

## [0.0.3] – 2026-12-13

### Parandatud
- Väljalaske töövoog võtab koodi nüüd tavalise git’iga, sest `actions/checkout` ei toeta SHA-256 hoidlaid.

## [0.0.2] – 2026-12-13

### Lisatud
- Projekti karkass: README, MIT-litsents, `.gitignore`, muudatuste logi.
- Automaatne väljalaske ja paketi töövoog (GitHub Actions).
- Installijuhend ja teekaart.
- README ja muudatuste logi tõlked 16 keelde (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Lisatud
- Esimene commit: hoidla koos oma README-ga.
