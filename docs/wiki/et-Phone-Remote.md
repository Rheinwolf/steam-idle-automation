# Kaugjuhtimine telefonist 📱

Juhtige arvutiprogrammi telefonist – ilma pilve ja kontota. Telefon räägib otse teie arvutiga.

## Kaks viisi

| | Brauserileht | Telefonirakendus |
|---|---|---|
| Installi | mitte midagi – avage leht, *Add to Home Screen* | Androidi `.apk` / iPhone’i `.ipa` väljalaskest |
| Mitu arvutit | ei | jah |
| Teavitused taustal | piiratud | jah |

## Sisselülitamine (arvuti)

*Sätted → Kaugjuhtimine telefonist* (2.8.9)

**1. Lülitage sisse**

Vaadake ja juhtige seda programmi telefonist. Kolm sammu ja valmis.

**2. Kus soovite telefoni kasutada?**

- **Ainult kodus:** Telefon ja arvuti on samas Wi-Fi-võrgus. Rohkem pole midagi seadistada.
- **Kodus ja teel olles:** Kodus käib kõik edasi teie Wi-Fi kaudu. Teel olles lisandub teie enda tasuta Cloudflare'i postkast. Seote telefoni ainult üks kord ja see vahetab nende kahe vahel ise.

## Sidumine (telefon)

### Ainult kodus

1. Telefon peab olema selle arvutiga samas Wi-Fi-võrgus.  
2. Avage telefonirakendus, puudutage „Lisa arvuti“ ja skannige see QR-kood. Ilma rakenduseta: skannige see kaameraga ja avage link brauseris.  
3. Kui Windows küsib tulemüüri kohta, klõpsake „Luba juurdepääs“.  
Seda teete iga telefoniga ainult üks kord.  

### Kodus ja teel olles

1. Avage telefonirakendus. Pole tähtis, kus olete, mobiilne andmeside ja VPN sobivad.  
2. Puudutage „Lisa arvuti“ ja skannige see QR-kood.  
Üks kord telefoni kohta on piisav. Pärast seda vahetab see ise: kodus teie Wi-Fi, teel olles teie postkast.  
Ärge näidake koodi kellelegi teisele, sest see laseb telefoni sisse.  

## Rakenduse installimine

- **Android:** laadige alla `SteamIdleAutomation-vX.Y.Z-Android.apk`, avage see ja lubage üks kord *Install unknown apps*. Värskendused installitakse vana versiooni peale.
- **iPhone:** laadige alla `…-iOS-unsigned.ipa`, installige [Sideloadly](https://sideloadly.io/) ja oma tasuta Apple ID-ga. Apple laseb sellistel rakendustel käia 7 päeva; Sideloadly uuendab neid, kuni see arvutis käib.

## Mida saate teha

Ülevaade edenemise ja järelejäänud ajaga; mänguaja, saavutuste ja tasuta pakettide käivitamine/peatamine; loendid otsinguga; üksikute mängude käivitamine; korraga käivate mängude arvu muutmine; logi lugemine; teavitused (siht saavutatud, paketid lisatud, käitus lõppenud). Saavutused algavad alles pärast kinnitust telefonis.

**Võrguühenduseta alarm:** kui arvutiga ei saa 30 minutit ühendust (15–240, arvuti kaupa seatav), teatab telefon teile üks kord ja uuesti siis, kui see on tagasi.

## Turvalisus

- **Vaikimisi väljas.**
- Iga päring vajab ühenduskoodi; 10 vale koodi lukustavad selle aadressi minutiks. *Uus kood* katkestab kõigi telefonide ühenduse.
- **Krüptitud (0.7.7):** HTTPS sertifikaadiga, mille arvuti teeb ise. QR-kood kannab selle sõrmejälge, nii et rakendus võtab vastu ainult *teie* arvuti (pinning) – keegi samas Wi-Fi-võrgus ei saa pealt kuulata. Alates 0.8.2 tehakse sertifikaat end tõestanud `cryptography`/OpenSSL teegiga.
- **Uus sertifikaat:** mitte kunagi / igal käivitamisel (vaikimisi) / iga X päeva või nädala järel. Seotud telefonid võtavad selle ise üle.
- Brauser hoiatab iga sertifikaadi puhul üks kord (omatehtud) – see on ootuspärane.

## Jääb seotuks (1.2.2)

- Ühenduskoodi, sidumisparooli, Steam API võtit, IsThereAnyDeali võtit ja AI võtit hoitakse failis `config.json` **krüptitult** (Windows DPAPI – neid saab avada ainult teie Windowsi konto selles arvutis). Vanemate versioonide avatekstis väärtused krüptitakse esimesel käivitamisel. Pärast rakenduse või arvuti taaskäivitamist ühendub telefon lihtsalt uuesti.
- Telefonirakendus hoiab oma seoseid telefoni turvahoidlas (Keystore / Keychain).
- **Uus IP-aadress?** Rakendus küsib koduvõrgust oma arvutit (sidumisparoolist tehtud ID järgi) ja võtab uue aadressi ise üle. iPhone: kõrvalt installitud rakendused ei pruugi seda otsingut saata tohtida – tippige uus aadress üks kord.

## Ühekordsed koodid (1.2.2)

- Rakendus ei saada enam püsivat koodi, vaid **8-kohalise ühekordse koodi** (TOTP, RFC 6238, HMAC-SHA256), mis muutub iga 30 sekundi järel ja tehakse sidumisparoolist. Kood, mille keegi kinni püüab, on pool minutit hiljem väärtusetu.
- Uus seos saab juhusliku **128-märgilise parooli**. *🔑 Ühekordsete koodide parool …* teeb uue või võtab teie enda oma (16–128 nähtavat märki). Muutmine katkestab kõigi telefonide ühenduse – skannige QR-kood uuesti.
- Telefoni ja arvuti kell võivad veidi erineda; rakendus parandab selle ise. Brauserileht kasutab edasi ühenduskoodi.

## Rakenduse sätted (1.2.2)

Hammasratta ikoon rakenduses: **Avakuva** – automaatne (otse arvutisse, kui näidatakse ainult üht), alati ülevaade, viimati avatud arvuti või üks kindel arvuti. **Näidatavad arvutid** – peitke arvutid, mida te ei kasuta; need jäävad seotuks.

## Telefonirakendus: otse peaarvuti juurde (2.2.4)

- **Ülevaate saab välja lülitada:** välja lülitatuna avaneb rakendus alati teie peaarvutiga ja nool ülal vasakul on kadunud. Teie teised arvutid ja „Lisa arvuti“ on siis sätete vahekaardil. Leiate selle rakenduse sätete ülaosast jaotisest *Avakuva*, samas valitakse ka peaarvuti.
- **Tee on näha:** arvuti nime all näete nüüd, kuidas telefon on ühendatud: koduvõrk, Tailscale või Cloudflare.

## Telefonirakendus: ping ja muudatuste logi (2.2.6)

- **Pinginupp:** ülevaates kaartide all. Vajutage seda, oodake, ja ilmuvad millisekundid kogu tee kohta telefonist arvutisse ja tagasi, koos sellega, millist teed see läks. Puudutus kaardil näitab viimaseid mõõtmisi, mida mõõdetakse, ja valikuid.
- **Muudatuste logi rakenduses:** puudutage sätetes rakenduse versiooni: iga versioon, uusim enne, teie keeles, otsinguga ning märgistega telefonis ja arvutis oleva versiooni juures. Koopia jääb telefoni, nii et seda saab lugeda ka internetita.

## Telefonirakendus: pingide ajalugu (2.3.3)

- **Iga ping jääb alles:** arvuti kirjutab iga mõõtmise oma vahemälu andmebaasi ja telefon laadib ajaloo sealt, päeva, nädala või kõige kohta. Uus telefon või uuesti installitud rakendus näitab vanu mõõtmisi kohe. Arvutis saate selle välja lülitada või määrata, kui kaua pinge hoitakse.
- **Kaks suunda:** telefonist arvutisse mõõdab aega telefon, arvutist telefoni arvuti. Mõlemad on edasi-tagasi teed, sest ühe suuna aeg vajaks kahte kella, mis on millisekundi täpsusega ühel meelel.

## Telefonirakendus: logi väikese terminalina (2.4.8)

- **Laadimine nagu häkkerifilmis:** avage *Logi* ja arvuti päris logi tuhiseb rida-realt läbi. Iga olekurida on mõõdetud: tee arvutini, krüptimine, kui kiiresti arvuti vastas ja mitu rida on kohal, arvuna ja protsentides.
- **Jääb reaalajas:** uued read ilmuvad alla ise. Kerige üles, et rahus lugeda, ja üks puudutus toob teid tagasi uusima rea juurde. Kogu logi saab kopeerida. Pärast programmi taaskäivitust näitab arvuti ka viimaseid varasemaid ridu.
- **Enam pole ekslikku „tühja“:** leht ütles „Logi on tühi“ ka siis, kui see veel laadis või arvuti ei vastanud. Nüüd ütleb see, mis toimub ja miks. iPhone’is täidab taust jälle ka kogu laiuse.
- **Kõik on seatav:** kiirus (või üldse ilma etenduseta), üks kord külastuse kohta või iga kord, roheline, merevaigukollane, valge või rakenduse värv, ridade arv, kirjasuurus ja reamurdmine.

### Logi telefonis on reaalajas ja nii pikk, kui soovite (2.7.4)

- **Reaalajas:** uus rida on telefonis samal hetkel, kui arvuti selle kirjutab, ka teel olles Cloudflare’i postkasti kaudu. Seni saabusid iga paari sekundi järel terved ridade pakid.
- **Nii palju ridu, kui soovite:** valige 100, 200, 500, 1000, 2000, 5000 või kõik, mis logifailis on, otse logi lehe ülaosas. Kõik tuhiseb läbi ja ka hiiglaslik fail on kiiresti ekraanil.
- **Kogu logifail:** telefon näitab nüüd seda, mida arvuti oma logifaili kirjutab, mitte ainult ridu programmi aknas. Saate tagasi lülitada ning valida reaalajas, iga 3, 5 või 15 sekundi järel või ainult käsitsi.
- **Mida selleks vaja on:** arvuti ja telefonirakendus alates sellest versioonist. Vanema arvutiga otsib leht uusi ridu iga 3 sekundi järel.

### Logi ei katke enam laadimise ajal (2.8.3)

- **Kõik jõuab päriselt kohale:** valikuga „Kõik“ võis logi mõne tuhande rea järel peatuda, sest üksainus kaotsi läinud vastus lõpetas kogu laadimise. Mobiilse andmesidega, VPN-i või Cloudflare’i postkasti kaudu juhtub seda kergesti. Nüüd küsib rakendus ise uuesti ja jätkab täpselt samalt realt, midagi pole puudu ega kahekordselt.
- **See kohandub liiniga:** tükid kasvavad kiirel ühendusel ja kahanevad halval. Kui ühendus on kauem ära, jääb kõik seni laaditu alles ja logi jätkab ise, niipea kui ühendus tagasi on, või valikuga „Jätka laadimist“. Selleks peab uus olema ainult telefonirakendus.

## Öelge arvutile, mida teha: häälkäsud telefonirakenduses (3.1.1)

- **Öelge või trükkige:** mikrofoninupp ülevaates avab lehe. „Käivita Portal 2“, „Peata kõik“ ja „12 mängu korraga“ töötavad ning arvuti leiab mängu üles ka siis, kui nimest saadi ainult pooleldi aru.
- **Enne näidatakse, siis tehakse:** näete, mida kuuldi ja mida arvuti teeks, ja alles teie puudutus viib selle ellu. Soovi korral tehakse see 3 sekundi pärast või küsitakse ainult kahtluse korral. Saavutuste avamine vajab alati omaette puudutust.
- **Uut teenust pole, kulusid pole:** kuulab telefoni kõnetuvastus, teie arvuti mõistab lauset 40 keeles. Androidi rakendus ei saa mikrofonile juurdepääsu; iPhone küsib üks kord.
- **iPhone: ka Siri ja otseteedega:** „Käsk rakendusele GAMING-PC“ küsib lauset, kordab, millest aru sai, ja teeb selle siis ära.

## Androidi rakendus: täiesti uuesti üles ehitatud Pixeli ilmes (2.5.0)

- **Google’i enda ehituskivid:** Androidi rakendus kasutab nüüd Google’i uusimat kujundust Material 3 Expressive: teie taustpildi värvid, suured arvud, liikuvad edenemislained ja päris mängude kaanepildid. See näeb välja ja liigub nagu Pixeli telefoni rakendused.
- **Kõik on jälle kohal:** iga leht, sõnum ja säte tuli kaasa, lisaks tunnid kokku reaalajas kahe kümnendkohaga ja paan kiirsätete jaoks. Allalaadimine kahaneb 58 MB pealt alla 4 MB.
- **Siduge veel üks kord:** installige see vana rakenduse peale ja skannige oma arvuti QR-kood uuesti. Rakendus tuletab seda meelde. Arvutis ei muutu midagi. Android 17 küsib ka, kas rakendus tohib teie koduvõrgu seadmetega suhelda.
- **Kaks päris rakendust:** mõlemad telefonirakendused on nüüd kirjutatud oma telefoni keeles, ühine Flutteri kood on kadunud. Seepärast lõpeb iOS 17-st vanematele mõeldud iPhone’i lisafail versiooniga v2.4.9.

## Aasta ülevaade on nüüd ka telefonis (2.7.7)

- **Teie arvuti isikutoimik, pühkides lehitsetav:** kaas, tööajakaart, vahetused, ülesanded, autasud ja soovituskiri, samade arvudega nagu arvutirakenduses. Ka siin langeb tempel alla ja seda on tunda.
- **Koos Steam Replayga:** Steami enda arvud seisavad teie arvuti omade kõrval. Steamilt küsib arvuti, nii et teie sisselogimine jääb arvutisse.
- **Kust selle leiab:** aasta ringi lehel „Teek“ ja uusaasta paiku otse telefonirakenduse avalehel. Tagasi saab vaadata ka varasematele aastatele.
- **Teie arvutis tehtud valikud kehtivad siin:** üle võetakse peidetud nimed, kaine kiri ja Steam Replay leht. Arvuti ja telefonirakendus vajavad seda versiooni või uuemat.

## Infotahvel pärast internetikatkestust (2.5.1)

- **Infotahvel telefonis:** järgmisel korral, kui telefonirakenduse avate, on selle peal üks kord tahvel: kui kaua arvuti ära oli, mis edasi käis ja mis kohale jõudis. Teade ütleb, millal arvuti on tagasi ja kuidas võrdlus lõppes.

### Märkige internetikatkestused nähtuks, vaadake neid hiljem järele ja näete kõiki IP-aadresse (2.8.5)

- **Nähtud tähendab läinud:** katkestuse märkusel on nupp „Märgi loetuks“. Pärast seda kaob see ülevaatest, arvutis ja igas telefonis. Varem jäi see terveks päevaks.
- **Katkestuste ajalugu:** arvuti paneb kirja, millal internet ära oli, kui kauaks ja kas pärast jõudis kõik Steami. Arvuti ja telefon näitavad seda jaotises „Internet ja IP-aadressid“, koos arvu, koguaja ja pikimaga. Kui kaua seda hoitakse, kas lühikesed katkestused loevad ja kas seda üldse kirjutatakse, on teie otsustada (*Sätted → Vahemälu*).
- **Millisel seadmel on milline IP:** sama leht loetleb arvuti ja teie telefonide aadressid: koduvõrk, mobiilivõrk, VPN ja aadress, mida näeb internet, koos riigiga. Puudutus kopeerib selle. Internetiaadress tuleb Cloudflare’ilt; selle saate välja lülitada.
- **Cloudflare jääb Cloudflare’iks:** telefonirakendus ütles mõnikord „Koduvõrk“, kuigi oli ühendatud Cloudflare’i kaudu. See pidas väärtust „veel teadmata“ koduks. Nüüd näitab see teed, mille viimane vastus tegelikult läbis, ja mitte midagi, kuni vastust polnud.

### Komistustraat: kui palju on puudu, miks ja kuidas seda parandada (2.8.6)

- **Enam pole „midagi on valesti“:** komistustraat nimetab iga mängu, mida see puudutab, koos tundidega rakenduses, tundidega Steamis, nende vahega ja ajaga, mis ajast Steam enam ei arvesta. Selle all on tõenäoline põhjus, näiteks internetikatkestus koos kellaaegadega, arvutis ja telefonis.
- **Parandus ühe puudutusega:** „Taaskäivita mäng“ lõpetab mängu, käivitab selle uuesti ja teeb puuduva aja tasa. Valikuga „Paranda ise“ teeb rakendus seda omapäi, kõige rohkem kaks korda mängu kohta; siis ütleb see, mis veel aitab. Mõlemad saab välja lülitada ja leht näitab, mida parandati ja kas Steam jälle arvestab.
- **Varasem alarm:** rakenduse värskendus ei alusta ootamist enam otsast. Juba lõppenud mängu puhul piisab alarmiks 30 puuduvast minutist kolme tunni asemel. Mõlemad piirid on sätetes.

## Androidi rakendus värskendab end ise (2.5.2)

- **Värskendab ise (Android):** rakendus otsib GitHubist uut versiooni, laadib selle alla ja installib. Lubage sellel üks kord rakendusi installida; alates Android 12-st see enam ei küsi. Vanemad telefonid näitavad iga kord Androidi küsimust. Nupp, millega seda kohe teha, on jaotise „Mis on uut“ ülaosas.
- **Nagu teile meeldib:** installi ise, laadi alla ja küsi, ainult teata või väljas. Jaotises „Täpsemalt“: kui tihti see otsib, ainult Wi-Fi kaudu, millal tohib installida, ainult laadimise ajal.
- **Enne installimist kontrollitud:** rakendus võrdleb faili kontrollsummat GitHubi omaga ja selle allkirja enda omaga. Fail, mis ei klapi, kustutatakse.
- **iPhone:** Apple ei luba arvutist installitud rakendusel end asendada. Rakendus ütleb, kui on uus versioon, ja viib failini.

## Androidi rakendus: tagasi vanemale versioonile ja uus nimi (2.7.5)

- **Tagasi vanemale versioonile:** avage Androidi rakenduse muudatuste logis vanem versioon ja puudutage „Mine vanemale versioonile …“. Hoiatus ütleb, mis võib valesti minna ja mille kaotate. „Jätka“ jääb 10 sekundiks lukku. Rakendus kontrollib GitHubi faili enne kasutamist.
- **Alates v2.7.5-st jääb kõik alles:** need versioonid asendavad üksteist mõlemas suunas, koos teie seotud arvutite, sätete ja sõnumitega. Rakendus paneb teie sätted enne kirja ja täidab tagasi tulles selle, mille vana versioon ära jättis.
- **Vanem kui v2.7.5:** Android lubab seda ainult pärast desinstallimist ja see kustutab telefonist seotud arvutid, sätted ja sõnumid. Rakendus paneb kontrollitud faili kausta „Downloads“ ja näitab kolme allesjäänud sammu. Arvutis ei muutu midagi.
- **Automaatsed värskendused pärast seda:** vaikimisi ainult teatab rakendus uutest versioonidest, et see ise jälle üles ei roniks. Selle valite jaotises *Rakenduse sätted → Rakenduse värskendused → Täpsemalt*.
- **Uus nimi:** telefonirakenduse nimi on Androidis ja iPhone’is nüüd *SIA: Remote Control*, ikooni all lühidalt *SIA Remote*. SIA tähendab Steam Idle Automation. Teie seotud arvutid jäävad. iPhone’is tagasiteed pole, sest Apple seda ei luba.

## Android: vidin avakuvale (3.1.0)

- **Teie arvuti avakuval:** vidin näitab edenemist, jäänud aega ja käivaid mänge koos kaanepiltidega, mis sihile lähenedes värviga täituvad. See kohandub oma suurusega, kitsast ribast terve loendini. Puudutus avab sobiva lehe või mängu, üks nupp küsib uuesti, teine käivitab või peatab. Saavutusi saab vidin ainult peatada, sest rakendus küsib enne, kui mõne avab.
- **Igal vidinal omad sätted:** milline arvuti, mänguaeg, saavutused, tasuta paketid või kõik ühe pilguga, hele või tume, läbipaistvus, tekstisuurus, mängude arv ja järjekord ning palju muud. Lisage see rakenduse sätetes või hoides sõrme avakuva vabal kohal; alates Android 12-st hoidke muutmiseks sõrme vidinal.
- **Aku vastu leebe, ka kodust eemal:** see küsib iga 30 minuti järel (seatav, või ainult puudutusel), teeb tühja aku korral pausi ja töötab ka teie Cloudflare’i postkasti kaudu. Kui rakendus või „Teata kohe“ on sees, kuulab see lihtsalt kaasa. Kui arvutit kätte ei saa, jäävad viimased arvud koos kellaajaga alles. Demos näitab see ainult väljamõeldud arvutit.
- **Android: valiku „Näita mängude kaanepilte“ saab välja lülitada:** siis ei laadi rakendus ega vidin Steamist pilte. Privaatsuspoliitika lubas seda lülitit juba varem, kuid seni oli see ainult iPhone’i rakenduses.

## iPhone: vidin jõuab Androidile järele (3.1.3)

- **Suur versioon, jäänud aeg ja nupud:** vidin on nüüd ka suur ja iPadis eriti suur, käivate mängude loendiga, mille kaanepildid täituvad värviga. See näitab jäänud aega. Üks nupp küsib uuesti, teine käivitab või peatab, mõlemad rakendust avamata. Saavutusi saab seal ainult peatada, sest rakendus küsib enne, kui mõne avab.
- **Igal vidinal omad sätted:** hoidke sellel sõrme ja valige „Edit Widget“. Milline arvuti, milline ala või kõik ühe pilguga, hele või tume, värv, tekstisuurus, mängude arv ja järjekord, kui tihti see küsib ja palju muud.
- **See küsib arvutilt ise:** iga 30 minuti järel, kui te teisiti ei vali, ka teie Cloudflare’i postkasti kaudu. Vähese energiatarbe režiimis teeb see pausi. Kui arvutit kätte ei saa, jäävad viimased arvud koos kellaajaga alles.
- **Tühi vidin ütleb, miks:** puudutus viib rakenduses uuele lehele, kus on põhjus, juhend ja eelvaade. iPhone’i fail nimetab nüüd sahtli, mida rakendus ja vidinad jagavad, et AltStore ja SideStore saaksid selle seadistada. Sideloadly ja tasuta Apple ID-ga jääb vidin arvatavasti ikka tühjaks.

## Telefoni sätted uues järjekorras, kõikjal algusest peale samad (3.1.5)

- **Kõik arvuti sätted ühes kohas:** telefonirakenduses on arvuti lehe lõpus nüüd kirje „Kõik arvuti sätted“. Seal on ka arvuti kujunduse leht ja paljud nupud töötavad sealtki, näiteks uus kontroll või proovisõnum. Mis töötab ainult arvutis, nagu võtmete sisestamine, sisselogimine ja kustutamine, on seal nimeliselt kirjas, mitte lihtsalt puudu.
- **Kõikjal samad sätted, algusest peale sees:** otse selle kohal valite, kas ja mida jagatakse. Teie arvuti ja selle telefonid lepivad nüüd ise kokku. Telefon ütleb seda üks kord ja üks puudutus võtab selle tagasi ning toob tema enda sätted tagasi. Kes on varem ei öelnud, jäetakse rahule.
- **Uus lüliti arvutis:** „Kaasa telefonid sünkroonimisse“ telefonist kaugjuhtimise sätetes, algusest peale sees. Telefonid, mis ei tohi sätteid muuta, jäävad välja.
- **Ikka kunagi ei jagata:** kujundust, värve ja kõike salajast. Seda, millega telefon võiks end ise välja lukustada, muudetakse endiselt ainult arvutis.

## Androidi ja iPhone’i rakendused ühel tasemel (3.1.4)

- **Android rakendust avamata:** reaalajas edenemise saab piirata mänguaja, saavutuste või tasuta pakettidega, see peatab kõik ühe nupuga ja näitab pöördloendust järgmise lõpetava mänguni. Rakenduse ikooni all hoides pakutakse olekut, mänguaega, tasuta pakette ja peatamist.
- **Android rakenduses:** käivitage ja peatage mäng otse loendist, jagage selle poelehte, filtreerige selle saavutusi ja vaadake, millal need avasite. Uued sätted: kui tihti arvud uuenevad, küsimus enne peatamist, vibratsioon ja peidetud eelvaade rakenduste vahetajas (Android 13 ja uuemad).
- **iPhone:** loendid laadivad ise edasi, kui lõppu jõuate. Kui iOS blokeerib kaamera või teavitused, ütleb rakendus seda nüüd ja viib õige sätteni, selle asemel et näidata musta pilti või mitte midagi.
- **Ühte jalga:** need sätted liiguvad nüüd Androidi ja iPhone’i vahel, ka see, milliseid tunde edetabel arvestab. Värvid ja kujundus jäävad igas seadmes eraldi. Mida lubab ainult üks süsteem, jääb sinna, näiteks enda värskendamine Androidis.

## Salvestamisnupp, et kõik ei muutuks kohe (3.1.6)

- **Salvestamisnupp:** sätted, mis ehitavad käiva loendi uuesti üles (minuteid mängu kohta, siht, järjekord, välistused ja muu), ootavad nüüd, kuni vajutate „Salvesta“. Salvestamine peatab kõik käivad mängud ja alustab uute sätetega uuesti. Aeg, mil need käisid, läheb arvesse.
- **Android ja iPhone:** samadel sätetel on seal sama nupp. Mitu muudatust lähevad arvutisse koos.

## Võrdle saavutusi (3.2.6)

- **Ka Androidis ja iPhone’is:** „Võrdle saavutusi“ rakenduse statistika lehel ja iga mängu lehel: edetabel, üks sõber ja mängu iga saavutus koos kuupäevaga. Arvutis otsustate, millised telefonid seda näha tohivad (`remote_friend_achievements`): nagu tundide puhul, kõik, need, millel on „Juhtimine“, ainult administraatori telefonid või mitte ükski. Teel on see krüptitud ja telefon ei salvesta sellest midagi.

## Kogu telefonirakendus reaalajas (3.7.1)

- **Mis arvutis juhtub, on kohe telefonis:** iga leht, mis näitab midagi teie arvutist, käib ise kaasas, kuni kord sekundis. See kehtib ülevaate, loendite, statistika, allalaadimiste ja kõigi teiste kohta. Seni küsis iga leht paari sekundi järel uuesti.
- **Teele läheb ainult see, mis muutus:** arvuti ootab, kuni miski on teisiti, ja saadab siis ainult selle osa. Kui midagi ei juhtu, ei saadeta peaaegu midagi.
- **Tasuta ka teel olles:** teie Cloudflare’i postkasti kaudu hoiab rakendus nüüd üht liini lahti, kuni te seda vaatate. Cloudflare loeb kakskümmend sõnumit sellel üheks päringuks. Arvuti loeb samuti kaasa: pärast paljusid tunde ühel päeval saadab see harvemini, iga 5 ja hiljem iga 30 sekundi järel, et tasuta piirangust jätkuks.
- **Seadistage oma postkast veel üks kord:** avatud liin vajab selle uut versiooni. Arvuti ütleb seda teile, kulub paar klõpsu ja ühtegi telefoni pole vaja uuesti siduda. Seni küsib rakendus teel olles paari sekundi järel nagu varem.
- **Android ja iPhone:** mõlemad rakendused oskavad seda. Rakenduse sätetes pakub „Värskendused reaalajas“ valikuid „Alati“, „Ainult otsesel teel“ ja „Väljas“. Päris iPhone’is pole seda veel proovitud.

## Mänguõhtu teie Steami sõpradega (3.6.7)

- **Androidis ja iPhone’is:** samad rühmad, filtrid ja loos, ka demos. Arvutis otsustate, millised telefonid seda näha tohivad (`remote_night`): nagu tundide puhul, kõik, need, millel on „Juhtimine“, ainult administraatori telefonid või mitte ükski. Nimed liiguvad krüptitult ja telefon ei salvesta neist midagi.
- Siis lähevad sellest arvutist telefoni teie sõprade nimed ja see, millised mängud neil on, alati krüptitud ühenduse kaudu. Steam näitab mõlemat niikuinii kõigile ja telefon ei salvesta sellest midagi.

## Võrrelge mänguaega sõpradega ka telefonis (3.2.1)

- **Android ja iPhone:** võrdlus teie Steami sõpradega avaneb nüüd rakenduse statistika lehelt: teie koht, kes on vahetult teie kohal ja all, kõik järjekorras ning iga mäng selle sõbra kõrval, kes seda kõige rohkem mängis. Kõik tunnid või viimased kaks nädalat, otsinguga.
- **Üks sõber:** puudutage nime, et näha kõrvuti iga mängu, mis teil mõlemal on, kõiki või ainult neid, kus üks teist on ees. „Loe uuesti“ küsib Steamilt uuesti, arvuti kaudu.
- **Nimed jäävad teie kätte:** need lähevad ainult seotud telefonidesse ja ainult krüptitud liini kaudu ning telefon ei salvesta neist midagi. Millised telefonid neid näha tohivad, määratakse arvutis: kõik, need, millel on „Juhtimine“, ainult administraatori telefonid või mitte ükski (`remote_friends`).

## Mõlemad ajad telefonis: praeguste mängude jaoks ja koos kõigi tasuta pakettidega (3.7.2)

- **Poolaeg, ausalt öeldud:** tasuta pakettide käimise ajal näitab telefoni mänguaja leht kahte aega, kumbagi oma protsendiga, ühtviisi Androidis ja iPhone’is: kuni praegused mängud on valmis ja kuni valmis on kõik, mida tasuta paketid veel toovad. Selle all on kirjas, mitu paketti on veel tulemas ja millal kõik peaks valmis olema. Ka brauserileht näitab seda.
- **Üks hinnang kõigile:** arvutirakendus, telefonid ja brauserileht arvutavad nüüd samade arvudega. Seni ei teadnud telefonid, et tasuta paketid aina mänge juurde lisavad või et saavutused võtavad mänguajalt kohti ära.

## Steami sisselogimine telefoniga töötab jälle, hoiatusega enne selle lõppemist (3.7.3)

- **Steam tahab oma silmaga näha:** Steami rakendus ei võta enam vastu sisselogimislinki, mille avab mõni muu rakendus, vaid nõuab skannimist. Seepärast näitab arvuti QR-koodi nüüd suurelt kõige ees ja telefonirakendus viib Steami skannerini, ühtviisi Androidis ja iPhone’is. Kui Steami rakendus on teises seadmes, saab telefon koodi ise näidata.
- **Hoiatus enne, kui tuled kustuvad:** kui sisselogimine ei saa end enam ise uuendada, näiteks pärast uut Windowsi, ütlevad arvuti ja telefon seda siis, kui see veel töötab, koos allesjäänud tundidega. Seni lõppes see päev hiljem lihtsalt ära. Mõlemad saab välja lülitada.

## Mänguaeg ehitatakse plokkidest, omaette lehel (3.1.7)

- **Plokid pika sätete loendi asemel:** mis käib, kui kaua ja mis järjekorras, määratakse nüüd mänguaja enda lehel. Plaan koosneb plokkidest, mis käivad üksteise järel, näiteks: enne tasulised mängud kuni 36 kuni 384 tunnini, siis iga tasuta mäng kuni 10 tunnini. Saate hoida mitut plaani ja nende vahel vahetada.
- **Android ja iPhone:** samad plokid avanevad rakenduse mänguaja lehelt.

## Kaardivalvur (3.3.1)

- **Ka Androidis ja iPhone’is:** kogumiskaartide leht ütleb, millal arvuti viimati vaatas, millal see uuesti vaatab ja miks see ootab. Ka kõik sätted on seal.

## Valvake ja hoidke alles oma Töökoja mode (3.5.9)

- **Androidis ja iPhone’is:** sama loend otsingu ja filtritega, ka demos. Sealt saate käivitada uue vaatamise või kopeerimise; failid jäävad alati arvutisse ja kaustu ei saadeta kunagi.
- Telefonid näevad mode koos seisu ja suurusega, mitte kunagi selle arvuti kausta. Koopiad tulevad alati arvutisse. Peidetud mängud jäävad peitu.

## Programmid, mis algavad ja lõpevad koos teie mängudega (3.5.8)

- **Androidis ja iPhone’is:** näete, millised programmid on lahti ja mis viimati juhtus, ka demos, ning saate igaüht sisse või välja lülitada. Telefon ei saa programmi lisada ega käivitada ega näe kunagi ühtegi faili ega kausta.
- Telefon näeb programmide nimesid, kas need on avatud ja mis viimati juhtus, mitte kunagi faili ega kausta. Telefonid, mis tohivad juhtida, saavad programmi sisse või välja lülitada. Lisada ega käivitada nad seda ei saa.

## Teie mängud teistest poodidest, võrreldes Steamiga (3.5.6)

- **Androidis ja iPhone’is:** sama loend otsingu ja filtritega, ka demos. Kaustu ei saadeta kunagi, peidetud mängud jäävad välja ja teie otsustate, millised telefonid seda näha tohivad.
- Telefon saab nimed, poed, kas mäng on installitud, teie tunnid ja vaste Steamis. Kausta ei saa see kunagi. Peidetud mängud jäävad välja.

## Teie enda märkmed, hinded ja olekud igale mängule (3.5.5)

- **Androidis ja iPhone’is:** lugege, kirjutage, hinnake ja kinnitage diivanil, ka demos. Kui märget on vahepeal arvutis muudetud, ei kirjutata midagi üle; selle asemel öeldakse seda teile. Telefon ei hoia koopiat ja teie otsustate, millised telefonid märkmeid näha tohivad.
- Telefon saab kõik, mida kirjutasite, teie hinded, seisud ja tunnid, alati krüptitult. Sellest ei jäta ta endale midagi. Telefonid, mis tohivad juhtida, saavad ka kirjutada. Peidetud mängud jäävad välja.

## Vaadake oma salvestusi Steami pilves ja kopeerige need arvutisse (3.5.3)

- **Androidis ja iPhone’is:** sama loend otsingu ja filtriga, ka demos, ning nupp, millega arvuti kopeerib ühe mängu või kõik. Koopiad jõuavad alati arvutisse ja telefon failinimesid ei näe.
- Telefonid näevad mänge ning nende failide arvu ja suurust, mitte kunagi failinimesid ega sisu. Koopiad lähevad alati arvutisse. Peidetud mängud jäävad välja.

## Kui palju inimesi teie mänge praegu mängib (3.5.2)

- **Androidis ja iPhone’is:** sama loend otsingu ja filtriga, ka demos. Peidetud mängud jäävad välja.
- Telefon saab teie mängude nimed, kui palju inimesi neid mängib, ja teie enda tunnid. Peidetud mängud jäävad välja.

## Vaadake, muutke ja taastage kõigi oma mängude käivitussuvandeid (3.5.0)

- **Androidis ja iPhone’is ainult lugemiseks:** käivitussuvand võib käivitada suvalise programmi, seepärast ei saa ükski telefon seda muuta. Nendes olevad paroolid ja võtmed tehakse mustaks, enne kui arvuti need saadab.
- Ainult lugemiseks: käivitussuvandid võivad käivitada mis tahes programmi, seega saab neid muuta ainult arvutis. Neis olevad paroolid ja võtmed mustatakse, peidetud mängud jäävad välja.

## Vaadake, millised DLC-d teie mängudel puuduvad ja mis need maksavad (3.4.9)

- **Ka Androidis ja iPhone’is:** leht „Teie mängude DLC-d“ teegis näitab samu loendeid. Telefon ei salvesta sellest midagi.
- Telefon saab puuduvate DLC-de nimed ja hinnad ning selle, mitu DLC-d teil iga mängu juures on. Peidetud mängud jäävad välja.

## Vaadake, milliseid teie mänge enam osta ei saa (3.4.7)

- **Ka Androidis ja iPhone’is:** leht „Enam mitte müügil“ teegis näitab sama loendit. Telefon ei salvesta sellest midagi.
- Telefon saab nende mängude nimed, mis ajast need kadunud on ja teie tunnid neis, soovi korral ka soovinimekirja omad. Peidetud mängud jäävad välja.

## Steami allalaadimised ühe pilguga (3.4.6)

- **Ka Androidis ja iPhone’is:** leht „Steami allalaadimised“ teegis näitab sama. Telefon, mis tohib juhtida, saab lasta idlemisel ruumi teha või jätkata. Telefon ei salvesta sellest midagi.
- Telefon saab selle nimed ja suurused, mida Steam laadib ja on laadinud, kiiruse ning selle, kas idlemine teeb ruumi. Kaustu mitte. Telefon, mis tohib juhtida, saab lasta idlemisel ruumi teha või jätkata.

## Töötage oma häbihunnik läbi (3.4.4)

- **Ka Androidis ja iPhone’is:** leht „Häbihunnik“ teegis näitab samu loendeid. Telefon, mis tohib juhtida, saab ka mängu olekut määrata. Telefon ei salvesta sellest midagi.
- Telefon saab teie mängude nimed koos seisuga, teie enda tunnid, läbimisaja ja selle, millal viimati päriselt mängisite. See saab mängu seisu ka määrata.

## Trofeekapp teie haruldaseimate saavutustega (3.4.3)

- **Ka Androidis ja iPhone’is:** leht „Trofeekapp“ teegis näitab samu loendeid ja lülitit. Telefon ei salvesta sellest midagi.
- Telefon saab teie haruldaseimate saavutuste nimed koos mängudega, punktid ja summad. Peidetud mängud jäävad välja.

## Päevik sellest, mida päriselt mängisite (3.4.1)

- **Ka Androidis ja iPhone’is:** leht „Mängupäevik“ teegis näitab samu loendeid. Telefon ei hoia sellest midagi ega saa midagi kustutada.
- Telefon saab teada, millal te millist mängu ja kui kaua mängisite, ning teie teegi tegelikud tunnid. Telefonist ei saa midagi muuta ega kustutada.

## Millised mängud võivad minna, kui ketas on täis (3.4.0)

- **Ka Androidis ja iPhone’is:** leht „Tee ruumi“ teegis näitab iga ketast ja sama loendit. Telefonid, mis tohivad arvutit juhtida, saavad mängu kaitsta. Telefonist ei saa midagi desinstallida.
- Telefon saab iga ketta lühinime, selle vaba ruumi ning iga mängu nime, suuruse, oma tunnid, viimase mängimise ja salvestuste varukoopia vanuse. Kaustu mitte. Telefonist ei saa midagi desinstallida.

## Ekraanipildid kopeeritakse ise teie enda kausta (3.3.8)

- **Ka Androidis ja iPhone’is:** leht „Ekraanipildid“ teegis näitab, mitu pilti igal mängul on ja mitmel on koopia. Telefonid, mis tohivad arvutit juhtida, saavad lasta uued kopeerida. Väikesed eelvaated telefonis on väljas, kuni te need arvutis lubate, sest ekraanipiltidel võib näha olla vestlusi või nimesid.
- Neisse telefonidesse lähevad ainult mängude nimed, arvud, kuupäevad ja suurused. Juhtimisõigusega telefon saab lasta ka uusi pilte kopeerida.
- Väljas, kuni selle sisse lülitate, sest ekraanipiltidel võib näha olla vestlusi või nimesid. Saadetakse ainult Steami väike eelvaade, umbes 200 pikslit lai, krüptitud ühenduse kaudu ja ainult siis, kui avate rakenduses mängu. Telefon seda ei salvesta.

## Steami kontroll märkab, kui Steam midagi muudab (3.3.7)

- **Ka Androidis ja iPhone’is:** leht „Steami kontroll“ teegis näitab iga rida, tähelepanu vajavad enne. Telefonid, mis tohivad arvutit juhtida, saavad kontrolli käivitada. Arvutis valite, millised telefonid seda näevad.
- Leht näitab ainult, millised vastused on ootuspärased, mitte kunagi seda, mis neis kirjas on.

## Teie Steami tase ja odavaim tee ülespoole (3.3.5)

- **Ka Androidis ja iPhone’is:** leht „Steami tase“ teegis näitab taset, eesmärki ja loendit. Telefonid, mis tohivad arvutit juhtida, saavad lasta Steamilt uuesti küsida ja odavamaid komplekte otsida. Arvutis valite, millised telefonid seda näevad.
- Neisse telefonidesse lähevad teie tase, XP ja odavaima tee märgid. Juhtimisõigusega telefon saab lasta arvutil ka Steamilt uuesti küsida.

## Salvestused varunduvad ise (3.3.4)

- **Ka Androidis ja iPhone’is:** leht „Salvestused“ teegis näitab, millistel mängudel on varukoopiad, millest ajast ja kui suured. Telefonid, mis tohivad arvutit juhtida, saavad seal varundamise käivitada. Ükski fail ei lähe telefoni ja varukoopiaid taastatakse ainult arvutis.
- Neisse telefonidesse lähevad ainult mängude nimed ning varukoopiate kuupäev ja suurus, mitte kunagi fail. Juhtimisõigusega telefon saab varundamist ka alustada.

## Soovihinnad teie soovinimekirjale (3.3.3)

- **Ka Androidis ja iPhone’is:** leht „Soovinimekiri ja pakkumiste alarm“ teegis näitab hindu, madalaimaid hindu ja pakkumise lõppu, otsingu ja filtritega. Telefonid, mis tohivad arvutit juhtida, saavad seal soovihindu määrata. Arvutis valite, millised telefonid loendit näevad, ja telefon ei hoia midagi.
- Loend, selle hinnad ja teie soovid lähevad siis sellest arvutist neisse telefonidesse, ainult krüptitud ühenduse kaudu. Soovi muutmiseks on vaja juhtimisõigusega telefoni.

## Osta puuduvad kaardid (3.2.7)

- **Ka Androidis ja iPhone’is:** „Osta puuduvad kaardid“ statistikas ja kogumiskaartide lehel. Arvuti teeb arvutused, telefon avab Steami lehe oma brauseris, kus peate olema sisse logitud.
- Kontrollige Steamis hindu ja vajutage seal nuppu. Steam esitab ostutellimused ja vajab selleks piisavalt raha teie Steami rahakotis. Ostetud kaarte ei saa nädal aega müüa ega vahetada. Veel avatud ostutellimusi siin ei arvestata.
- **Kõik, mitte ainult esimesed kümme:** arvuti loeb nüüd kõigi sobivate komplektide hinnad vähehaaval, olenemata sellest, kas telefon on avatud. See küsib Steami jaoks piisavalt aeglaselt, nii et pikk loend võtab mõne tunni, ja pärast taaskäivitamist jätkab see sealt, kus pooleli jäi. (3.9.8)
- **Vana hind jääb nähtavale, koos kuupäevaga:** varem kadus see kuue tunni pärast ja tuli tagasi kui „hind teadmata“. Ostukorvi ei täideta endiselt kunagi vanade hindadega; arvuti küsib enne Steamilt uuesti. (3.9.8)
- **Näete, kui kaugel see on:** arvuti ja telefon näitavad näiteks „120 / 507“ ja ütlevad, miks mõni hind veel puudub. (3.9.8)
- **Lõpetage, mida alustasite:** loend näitab nüüd ainult seda, mis iga komplekti järgmisest märgist veel puudu on, nii et 22 kaardist komplekti kohta saab peotäis. Arvestus kuni valitud märgi tasemeni on ühe puudutuse kaugusel. (4.0.1)
- **Järjestage omamoodi:** vähim puuduvaid kaarte, odavaim, enim mängitud või nime järgi, nüüd ka telefonis. (4.0.1)
- **Mida see annab:** leht ütleb, mitu märki ja umbes kui palju raha järgmine Steami tase nõuab ning mitu XP-d annavad kõik pooleli komplektid kokku. Täis komplektid ja kaardid, mis veel tasuta langevad, loetakse eraldi. (4.0.1)

## Sõpradele nähtamatu (3.2.9)

- **Ka Androidis ja iPhone’is:** mänguaja ja saavutuste lehed näitavad, kas olete peidus, ja „Näita mind kohe“ või „Peida mind jälle“ muudab seda selle käituse ajaks. Ka kõik sätted on telefonis.
- Mängude idlemise ajal näitab Steam teid sõpradele võrgust väljas olevana. Pärast tuleb teie vana olek tagasi. Teie profiilil ei muuda see midagi: tunnid ja hiljuti mängitud mängud jäävad seal nähtavaks nii, nagu teie privaatsussätted lubavad.

## Makstud hinnad (3.3.0)

- **Ka Androidis ja iPhone’is:** leht „Makstud hinnad“ teegis näitab summasid, oste ja tähtaegu, otsingu ja filtritega. Seda näevad ainult administraatori telefonid, kui te arvutis teisiti ei vali, ja telefon ei hoia midagi.
- Mida ostsite ja mis see siis maksis, läheb sellest arvutist neisse telefonidesse, ainult krüptitud ühenduse kaudu. Makseandmeid ei loeta ega saadeta.

## Müüge kogu inventar omas tempos (3.2.5)

- **Android ja iPhone:** arvuti müümise ajal näitab avaleht sama koos pausi, peatamise ja kiirusega. Telefon ei alusta kunagi müüki ega kinnita seda.
- **Et Steam Guard jõuaks järele:** soovi korral tehke teatud arvu esemete järel pikem paus, oodake, kuni liiga palju pakkumisi on veel kinnitamata, ja valige järjekord (nagu loendis, kalleimad või odavaimad enne, mängude kaupa). Kinnitamine jääb teile, Steami rakenduses.

## Peitke üksikuid mänge igas loendis (3.2.2)

- **Android ja iPhone:** puudutage mängu, seejärel „Peida mäng“. Leht *Loendid* näitab, mitu on peidus, ja toob tagasi ühe või kõik.
- **See käib edasi:** peidetud mäng idleb endiselt ja läheb kogusummadesse kirja. See ongi vahe välistusloendiga, mis peatab mängu, aga näitab seda edasi.

## Androidi rakendus: proovige ilma arvutita (2.9.0)

- **Demo:** *Proovi demot* tühjal avalehel (või rakenduse sätete lõpus) avab väljamõeldud arvuti väljamõeldud mängudega. Iga lehte saab avada ja kasutada, midagi ei saadeta. iPhone’i rakenduses on see juba mõnda aega.
- **Mida rakendus teeb, ühes kohas:** rakenduse sätete lõpust leiate nüüd, milleks rakendus on, mida Steami reeglid selle kohta ütlevad, privaatsuspoliitika ja lähtekoodi.
- **Valmis Google Play jaoks:** iga väljalase sisaldab nüüd ka poe jaoks mõeldud faili (`Google-Play.aab`). Selles oleval rakendusel pole oma värskendajat, sest seda teeb seal Google Play. GitHubist pärit rakendus värskendab end ise nagu varem.
- **Demos näete ainult demot:** kuni see on lahti, käivad teavitused, püsiv teade, paan ja vidinad ainult väljamõeldud arvuti kohta. Teie päris arvuti idleb edasi, kuid telefon sellest ei teata. Kui demost lahkute, on see ise tagasi ja demos oldud aeg ei lähe kirja katkestusena. Kui jätate demo lahti ja panete telefoni ära, teatab teie arvuti umbes tunni pärast jälle. (2.9.9)
- **Android: „Edenemine reaalajas“ kustub kohe:** edenemine olekuribal jäi pärast väljalülitamist kuni neljaks minutiks alles, sest telefon ootas veel arvuti vastust. Nüüd kaob see kohe ja püsib kadunud, ka pärast teavituste välja- ja sisselülitamist. Väike vaikne teade kuulub valiku „Teata kohe“ juurde; Android nõuab seda, kuni liin on lahti. (2.9.9)

## Telefonide haldus: igal telefonil oma võti ja õigused (2.5.7)

- **Iga telefon omaette:** *Sätted → Kaugjuhtimine telefonist* loetleb kõik seotud telefonid nime, seadme, viimase nägemise aja ja teega. Igaüht saab eraldi ümber nimetada ja välja logida, teised jäävad seotuks.
- **Õigused:** igale telefonile Ainult vaatamine, Juhtimine või Administraator. Teisi tohib hallata ainult administraatori telefon. Arvuti kontrollib õigusi iga üksiku päringu juures; rakendus ainult peidab selle, mis pole lubatud.
- **Välja logitud tähendab väljas, ka teel olles:** igal telefonil on nüüd oma võti arvuti ja Cloudflare’i postkasti jaoks. Seni ei sulgenud uus kood postkasti vanade telefonide eest. Arvuti palub vanema postkasti veel kord seadistada; telefonid ei märka sellest midagi.
- **Uuesti siduda pole vaja:** juba seotud telefonid jätkavad nagu varem ja toovad oma võtme uue rakendusega ise. Välja logitud telefon ütleb seda sõbralikult ja pakub uuesti sidumist.
- **Ka ilma aknata:** `steam-idle phones` teeb sama käsureal ja administraatori telefon teeb seda telefonirakenduses.

## Programmi sätted telefonis (2.9.8)

- **Peaaegu iga arvutiprogrammi lüliti, arv ja valik on nüüd telefonis:** jaotises *Sätted → Programmi sätted*, samade lehtedega nagu aknas. Mida muudate, kehtib arvutis kohe, kodus ja teel olles.
- **Leidke, ärge kerige:** üks otsing käib läbi kõik lehed. Iga säte näitab, mida see teeb ja mis on soovitatav, ja üks puudutus toob soovituse tagasi.
- **Teie otsustate, kes tohib:** telefonid õigusega „Ainult vaatamine“ lihtsalt vaatavad. Valiku *Juhtimisõigusega telefonid tohivad programmi sätteid muuta* saab välja lülitada. Ligipääsu, sisselogimiste ja muude teenuste lehed vajavad alati administraatori telefoni.
- **Endiselt ainult arvutis:** tabelid, sisselogimised, nupud, kujundus ja mõned asjad, mis võiksid teid välja lukustada. Paroolid ja võtmed ei liigu kunagi, telefon näeb ainult, kas mõni on salvestatud. Muud järgneb samm-sammult.

## Selle seadme nimi (2.7.3)

- **Enam pole nimetut „iPhone’i“:** arvuti näitab nüüd ise täpset mudelit, näiteks „iPhone 17 Pro“. Juba seotud telefonid teatavad selle järgmisel korral, kui arvutini jõuavad, keegi ei pea uuesti siduma.
- **Nimi iPhone’i sätetest:** Apple peidab seda rakenduste eest. Rakendus Shortcuts tohib seda lugeda ja edasi anda: *Sätted → Selle seadme nimi* telefonirakenduses näitab nelja sammu. Automaatikaga püsib see ise ajakohane.
- **Või oma nimi:** samas kohas saate selle sisse trükkida või alati mudelit näidata. Arvutis antud nimi on eesõigusega.

### Androidi telefonid näitavad oma mudelit (2.8.7)

- **„Galaxy S24 Ultra“, mitte „SM-S928B“:** telefonide loendis ilmub Androidi telefon nüüd ise mudelinimega, mille all seda müüakse. Rakendusega on kaasas üle 12 000 telefoni ja tahvli Google’i avalikust seadmete loendist, internetist ei otsita midagi.
- **Teie otsustate:** *Rakenduse sätted → Selle seadme nimi* pakub mudelit (soovitatav), Androidi sätetes olevat nime või teie enda oma. Arvutis antud nimi on eesõigusega.
- **Soovi korral tootja ees:** uus lüliti teeb nimest „Pixel 8“ nime „Google Pixel 8“ ja nimest „iPhone 17 Pro“ nime „Apple iPhone 17 Pro“. See on olemas Androidis ja iPhone’is ning alguses väljas.
- **Uuesti siduda pole vaja:** juba seotud telefonid teatavad selle järgmisel korral, kui arvutini jõuavad. Nüüdsest teatavad need ka uue nime või uue Androidi versiooni.
- **iPhone: tootja lüliti silma all:** „Näita tootjat mudeli ees“ on nüüd otse *rakenduse sätetes*, mitte ainult „Selle seadme nimi“ taga. Kui teie telefon kasutab oma nime, ütleb lüliti, et see praegu midagi ei muuda. Seda ütleb ka Android. (2.9.3)

## Sõnumside arvuti ja telefonide vahel, otspunktkrüptimisega (2.5.8)

- **Kirjutage üksteisele:** uus leht *Sõnumside* saadab sõnumeid arvutist telefoni ja tagasi. Mitme telefoniga on kahevestlused ja rühmad, ka telefonist telefoni. Kodus Wi-Fi kaudu, teel olles teie enda Cloudflare’i postkasti kaudu.
- **Otspunktkrüptimisega:** saatev seade pitseerib iga sõnumi ja avada saavad selle ainult saajad. Seda ei saa lugeda Cloudflare ega kahe telefoni vahel ka vahepealne arvuti. Vanad võtmed visatakse regulaarselt ära ja välja logitud telefon uusi sõnumeid ei saa.
- **Täiesti salajane:** katke sõnumid kinni, kuni keegi neid puudutab, laske neil end pärast lugemist hävitada, võrrelge 60-kohalist turvanumbrit või hävitage kõik ühe nupuga.
- **Teie otsustate:** mida teavitus välja lobiseb, kas teised näevad, et olete midagi lugenud, kui kaua sõnumid alles jäävad ja kui tihti võtmed vahetuvad. Rakenduses ütleb „Mis on kaitstud“, mis on turvaline ja mis mitte.

**Mis on kaitstud**

- Iga sõnum pitseeritakse saatvas seadmes ja avaneb ainult vastuvõtvates (HPKE koos X25519 ja AES-256-ga, allkirjastatud Ed25519-ga). Seda ei saa lugeda ei Cloudflare ega kahe telefoni vahel ka vahepealne arvuti.
- Arvuti näeb, kes kellele ja millal kirjutab ning umbes kui palju. Cloudflare näeb ainult, et midagi läheb mööda.
- Kirjavõtmeid vahetatakse korrapäraselt ja visatakse ära. Mida keegi täna salvestab, seda ei saa mõne nädala pärast enam avada, isegi mitte varastatud seadmega.
- Kaitsmata: lukustamata või nakatunud seade, ekraanipildid, keegi, kes vaatab üle õla. Kuni te pole turvanumbrit võrrelnud, võetakse esimest võtit usalduse peale. Tuleviku kvantarvutid võiksid salvestatud kirju avada.
- Kui kõigis seadmetes on samad sätted, jagavad osalejad üksteisega oma sätteid, pitseeritult nagu iga sõnum. Keegi ei osale ilma jah-sõnata selles seadmes endas. Kes osaleb, saab muuta sätteid ka teiste jaoks, näiteks millal vanad sõnumid kustutatakse.
- Ükski välisekspert pole seda sõnumsidet kontrollinud. Päris stardikoodide jaoks kasutage palun endiselt punast telefoni.

**Sõnumside: samad sätted kõigis seadmetes (2.9.5)**

- **Üks lüliti, ja kõik seadmed on ühel meelel:** lülitage sõnumside sätetes sisse „Samad sätted kõigis seadmetes“. Muutke midagi ühes seadmes, näiteks kui kaua sõnumid alles jäävad, ja see muutub arvutis ja igas telefonis, mis kaasa lööb, ühtviisi kahevestlustes ja rühmades.
- **Küsitakse üks kord, siis mitte kunagi enam:** iga teine seade näitab küsimust üks kord ja enne teie jah-sõna seal midagi ei muutu. Pärast seda käib see ise, ka teel olles. Väljas olnud seade jõuab järele järgmisel korral, kui on võrgus.
- **Ka rühmad:** rühma ümber nimetada ja selle liikmeid muuta saate igast seadmest, mis kaasa lööb, mitte ainult sellest, mis selle lõi.
- **Teie otsustate, mida jagatakse:** jaotises „Mida see seade teistega jagab“ saab iga seade üksikuid sätteid enda teada jätta või igal ajal jälle lahkuda. Sätted liiguvad pitseeritult nagu iga sõnum. Kõik seadmed vajavad seda versiooni.

**Samad sätted kõigis seadmetes, mitte ainult sõnumsides (2.9.7)**

- **Üks muudatus, ja see kehtib kõikjal:** valikul „Samad sätted kõigis seadmetes“ on nüüd oma leht arvuti ja telefonide sätetes. Peale sõnumside hõlmab see teavitusi, logi, pingi, muudatuste logi, värskendusi, teed arvutini ja muud. Arvuti lööb kaasa sätetega, mis tal telefonidega ühised on.
- **Mis jääb igale seadmele:** kujundust, värve, tekstisuurusi, sisselogimisi, võtmeid ja kaustu ei jagata kunagi. Jaotises „Jagatakse muudest sätetest“ saab iga seade ka terveid teemasid välja jätta.
- **Juba sisse lülitatud?** Siis küsib iga seade veel korra, kas ka muud sätted tohivad kaasa lüüa. Kuni te jah ei ütle, jagatakse ainult sõnumsidet. Kõik seadmed vajavad seda versiooni.

## iPhone’i rakendus Liquid Glassiga (1.4.2)

- Alates 1.4.2 on iPhone’i rakendus oma platvormi keeles (SwiftUI). **iOS 26-s** on see joonistatud Apple’i *Liquid Glassiga*; iOS 17–18-s mattklaasiga. Installige `…-iOS-unsigned.ipa` Sideloadlyga nagu seni – teie seotud arvutid jäävad alles.
- **Sätted → Kujundus** valib välimuse (automaatne, Liquid Glass, mattklaas, täisvärvi kaardid), läbipaistva või tavalise klaasi, rõhuvärvi, tausta (virmalised, värviüleminek, mängu kaanepilt, ühevärviline), tumeda/heleda ja vibratsiooni. **Täpsemalt** avab nurgaraadiuse, vahed, sulandumise, vahekaardiriba ja olekuriba (iOS 26), kaanepildid, rõnga või riba, värskendamise intervalli, logi suuruse ja küsimuse enne peatamist. Soovitatud väärtused on märgitud.
- Rakenduse ikoon järgib avakuva: hele, tume, toonitud ja iOS 26-s läbipaistev või toonitud klaas. iOS 17-st vanemad iPhone’id saavad kasutada klassikalist Flutteri versiooni (`…-iOS-Flutter-classic.ipa` versiooni v2.4.9 arhiivis All-Files, viimane).

## iPhone’i rakendus iga üksikasja ja uue kujundusega (2.0.5)

- **Iga kaart avaneb:** mänguajal, saavutustel, tasuta pakettidel, teegil, kogutundidel, komistustraadil ja Steami sündmustel on nüüd igaühel oma leht. Samuti igal mängul, koos hinna, läbimisaja, ProtonDB ja saavutustega. Salajased jäävad kaetuks, kuni neid puudutate. Androidi rakenduses on samad lehed.
- **Uus ilme iOS 27 jaoks:** kaanepildid täituvad alt üles värviga, kuni siht on käes, suured arvud ütlevad ühe pilguga, mis toimub, ning kaardid ja nupud on Liquid Glass. Vanemad iPhone’id alates iOS 17-st saavad mattklaasi.
- **Ka väljaspool rakendust:** reaalajas tegevus lukustuskuval ja Dynamic Islandis, vidinad, lülitid juhtimiskeskuses, Siri ja otseteed ning vibratsioon. Kõike saab sätetes välja lülitada või muuta.
- **Aus märkus:** Sideloadlyga installituna näitavad vidinad arvude asemel arvatavasti ainult vihjet, sest allkirjastamata failil puudub Apple’i luba ühise kausta jaoks. Seni on lisad töötanud ainult Apple’i simulaatoris, mitte päris iPhone’is.

## iPhone’i rakendus: nimi, demo ja AltStore (2.0.6)

- **Uus nimi iPhone’is:** rakenduse nimi on nüüd *Idle Remote*. See pole Valve’i ametlik toode. Arvutiprogramm ja Androidi rakendus hoiavad oma nimed ja teie seotud arvutid jäävad.
- **Proovige ilma arvutita:** *Proovi demot* avakuval või jaotises *Teave* avab iga lehe väljamõeldud arvuti ja väljamõeldud mängudega. Riba ütleb seda, midagi ei lähe Steami ja üks sekund on nagu üks minut.
- **TestFlight ja AltStore PAL on ette valmistatud, aga veel mitte avatud.** Need vajavad tasulist Apple’i kontot ja Apple’i kontrolli iga versiooni jaoks. Seni installige Sideloadlyga nagu varem. AltStore PAL on saadaval ainult EL-is, Jaapanis ja Brasiilias.

## Teavitused otse telefonirakendusest (2.3.7)

- **Android: kohe, ilma teise rakenduseta:** telefonirakendus hoiab arvutiga omaenda liini, kodus otse ja teel olles teie enda postkasti kaudu. Android näitab selle kohta väikest vaikset teadet, mille saate peita. Teie valite, millest teatatakse.
- **iPhone: ette valmistatud, pole valmis:** päris tõuketeated vajavad tasulist Apple’i arendajakontot ja võtit teie enda Cloudflare’i postkastis. Seni otsustab iOS, millal rakendus vaadata tohib, nii et teade võib hilineda.
- **Testinupp:** arvutis ja telefonirakenduses. Rakendus ntfy jääb teise teena alles, kuid seda pole enam vaja.
- **Kui kasutate postkasti:** seadistage see arvutis veel üks kord, siis jõuavad teated ka teel olles kohe kohale. Telefonid jäävad seotuks.

**Telefonirakendus annab uutest versioonidest teada (4.0.2)**

- **Telefon annab märku, kui uus versioon on väljas:** teade nimetab versiooni ja ütleb ühe reaga, mis on uut, rakenduse keeles. Puudutus avab muudatuste logi.
- **Ei mingit uut teadete tulva:** esimesest versioonist teatatakse kohe, kõik, mis järgneb kuue tunni jooksul, tuleb koos ühe teatena. Võimalik on ka kord päevas või igaüks eraldi või üldse mitte.
- **Android ja iPhone:** mõlemad rakendused oskavad seda. Ilma Apple’i tõuketeadeteta otsustab iOS, millal iPhone tohib vaadata, nii et seal võib teade hilineda tunde. Rakendus ütleb seda lüliti kõrval.
- **Versiooni leiab teie arvuti:** arvutiprogramm annab selle edasi, niipea kui failid on valmis, isegi kui see on end just ise värskendanud. Selleks peab selle enda värskenduste otsing olema sisse lülitatud.

**Teavitused: üks teade 29 asemel ja korrastatumad sätted (2.9.6)**

- **Üks teade 29 asemel:** uued tasuta paketid ja lõpetatud mängud kogutakse kokku ja need saabuvad koos, näiteks „Uusi tasuta pakette kohal: 29 💸“, esimesed nimed selle all. Nüüd arvestatakse ka pakette, mille programm lisab ise kohe, kui need ilmuvad.
- **Enne mis, siis millal:** telefonirakenduse teavituste leht küsib nüüd selles järjekorras, millest soovite kuulda ja millal: niipea kui on vaikne, kindla vahega, kord päevas või kohe. „Millal“ kehtib kõigile selle arvuti telefonidele ja seda saab muuta telefonis ja arvutis.
- **Rämpsposti sõpradele:** iga pakett omaette teatena on endiselt olemas, nimega „Kohe, igaüks eraldi (palju teateid)“. See pole lihtsalt enam vaikimisi.
- **ntfy kolis tahapoole:** lisarakendus on kokku volditud ja paremini lahti seletatud. Androidis pole seda kellelegi vaja, telefonirakendus teatab ise. Sellest on abi ainult iPhone’is, kui teated peavad kohale jõudma kohe.

## Tõuketeade telefoni (1.8.8)

Jõuab telefoni ka siis, kui telefonirakendus on suletud või olete kodust eemal. Teateid näitab tasuta rakendus ntfy. Need käivad läbi selle serveri, mis saab neid lugeda ja näeb selle arvuti internetiaadressi.

1. Installige telefoni tasuta rakendus ntfy (App Store või Google Play).
2. Puudutage seal + ja sisestage allolev kanali nimi.
3. Saada test.

- **Kuidas see töötab:** Apple ei luba Sideloadlyga installitud rakendustele tõuketeateid, seepärast võtab teated vastu tasuta rakendus *ntfy* (iPhone ja Android). Lülitage see sisse, sisestage ntfy-s üks kord privaatne kanal, saatke proovisõnum.
- **Alarm, kui arvuti vait jääb:** kui arvuti hangub või kaotab voolu või interneti, heliseb telefon 30 minuti pärast (seatav). Alarm ootab serveris valmis ja arvuti lükkab seda edasi, kuni elus on.
- **Ka telefonist:** telefonirakendustes on uus jaotis, mis lülitab tõuketeated sisse, näitab ja kopeerib kanali ning saadab proovisõnumi.
- **Teie otsustate:** vaikimisi välja lülitatud, sest teated läbivad ntfy serveri. Määrata saab, millest teatatakse, vaikse aja, kokku kogumise, tähtsuse, päevase piiri, oma serveri ja muud, ka serverirežiimis ilma aknata.
- ntfy.sh lubab internetiaadressi ja päeva kohta piiratud arvu teateid. VPN-i taga jagate neid võõrastega. Tasuta ntfy konto ja selle tokeniga on teil oma kogus.

## Hommikuaruanne (1.9.6)

Lühike teade igal hommikul: mitu tundi tuli pärast viimast aruannet juurde, uued tasuta mängud, saavutused ja vead. Mis läheb teie telefoni võõra tõuketeenuse serveri kaudu, sisaldab ainult arve, kui te seal mängude nimesid ei luba.

- **Igal hommikul teie telefonis:** mitu tundi viimasest aruandest alates lisandus ja millistele mängudele, uued tasuta mängud, saavutused, vead ja mis just praegu käib. Aruanne saabub telefonirakendusse ja ka ntfy kaudu, kui tõuketeated on sisse lülitatud.
- **Midagi ei loeta kaks korda:** programm jätab meelde pildi teie teegist ja võrdleb seda järgmisel hommikul. Vahepealsed peatamised, pausid ja värskendused ei muuda midagi.
- **Kodust lahkub vähe:** ntfy serveri kaudu läheb ainult arve. Mängude nimed jõuavad sinna ainult siis, kui te selle ise sisse lülitate.
- **Teie otsustate:** kellaaeg ja päevad, mis selles on, mitu nime, kui hilja see veel tulla tohib, kui arvuti väljas oli, ja et teadet ei tule, kui midagi pole juhtunud. Nupp näitab aruannet igal ajal.

## Steami sisselogimine telefoniga (2.0.3)

Kui tasuta paketid vajavad uut sisselogimist, alustab seda üks puudutus telefonirakenduses. Arvuti näitab QR-koodi, skannite selle Steami ametliku rakendusega ja kinnitate seal. Ükski parool ei käi sellest programmist läbi. Vajab krüptitud kaugjuhtimist telefonist.

- **Alustage telefonis, skannige arvutis:** kui Steami sisselogimine on aegunud, näitab telefonirakendus, milline arvuti küsib. Üks puudutus ja see arvuti näitab QR-koodi, te skannite ja kinnitate selle Steami ametlikus rakenduses ning tasuta paketid jätkavad sealt, kus pooleli jäi.
- **Teie parool jääb Steami:** see ei läbi kunagi seda programmi. Link liigub ainult krüptitud ühenduse kaudu teie telefoni, mitte kunagi ntfy kaudu ega logisse. Kinnitage ainult siis, kui olete just ise puudutanud.
- **Uuendab end ise:** arvuti hoiab kinnitatud sisselogimist AES-256-ga krüptituna ja uuendab seda ilma brauserita. Selle saate välja lülitada ning määrata ka teate telefoni, ooteaja ja nime, mida Steam näitab.
- **Aus märkus:** Steamilt lingi küsimist prooviti päriselt. Kõike pärast kinnitamist on seni proovitud ainult jäljendatud Steamiga.

## Steam Deck (1.9.2)

Plugin [Decky Loaderile](https://decky.xyz/) näitab idlemise olekut mängurežiimis. Deck ainult vaatab ja annab käske; idlemine ise käib endiselt arvutis.

1. **Hankige Decky:** installige Decky Loader töölauarežiimis, kui teil seda veel pole.
2. **Laadige plugin alla:** endiselt töölauarežiimis laadige väljalaskest alla `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip`. Ärge pakkige seda lahti.
3. **Installige:** tagasi mängurežiimis vajutage nuppu **…** → Decky (pistiku ikoon) → hammasratas. Lülitage jaotises *General* sisse *Developer mode*, siis valige *Developer → Install Plugin from ZIP File → Browse*.
4. **Siduge:** lülitage arvutis sisse kaugjuhtimine telefonist. Pluginis valige *Otsi koduvõrgust* või tippige aadress, võrrelge sõrmejälge arvutis olevaga ja tippige 8-märgiline kood.

- **Näitab:** mänguaega, saavutusi ja tasuta pakette koos edenemise ja järelejäänud ajaga, praegu käivaid mänge ja seda, miks midagi on pausil. Täpp ikoonil ütleb selle ühe pilguga: roheline = käib, kollane = ootab, hall = väljas, punane = arvutiga pole ühendust.
- **Teated:** siht saavutatud, kõik valmis, paketid lisatud, peatatud; rohkem jaotises *Sätted*, lisavalikud jaotises *Täpsemalt*.
- **Turvalisus:** sama krüptimine, sertifikaadi kontroll ja ühekordsed koodid nagu telefonirakendusel. Seos on Deckis failis, mida saab lugeda ainult Decki kasutaja; fail ise pole krüptitud. *Uus kood* või uus parool arvutis lukustab kadunud Decki välja.
- **Värskendused:** Decky ei värskenda ZIP-failist installitud pluginaid ise. Installige uus ZIP samamoodi; teie seos jääb alles.
- **Aus märkus:** seni proovitud ilma päris Steam Deckita. Üllatusi on kõige tõenäolisem oodata puldi fookuses, ekraaniklaviatuuris ja ooterežiimis.

## Teel olles

### Kaugjuhtimine telefonist teel olles (ilma VPN-ita) (2.1.6)

Saate selle arvutiga ühendust kõikjalt. Telefon ja arvuti kohtuvad postkastis teie enda tasuta Cloudflare’i kontol. Cloudflare kannab ainult pitseeritud kirju: need on krüptitud ja võti on ainult sellel arvutil ja teie seotud telefonidel.

1. Looge Cloudflare’is tasuta konto (või kasutage olemasolevat).
2. Ava tokeni leht. Kõik on juba täidetud: „Continue to summary“, seejärel „Create Token“, ja kopeerige see.
3. Kleepige see siia ja seadistage. Programm kasutab tokenit üks kord ega hoia seda alles.
4. Seejärel siduge telefon QR-koodiga. Üks kord on piisav, nii kodu kui ka tee jaoks.

- **Jõudke oma arvutini kust tahes:** telefon ja arvuti kohtuvad väikeses postkastis teie enda tasuta Cloudflare’i kontol. Seadistage see üks kord mõne klõpsuga sätete rühmas Kaugjuhtimine telefonist. Telefonirakendused õpivad tee ise ära järgmisel korral, kui neid kodus avate, ilma uue QR-koodita. Kodus räägivad need arvutiga endiselt otse.
- **Keegi ei loe kaasa:** iga sõnum pitseeritakse AES-256-ga, enne kui see arvutist või telefonist lahkub. Cloudflare kannab ainult suletud ümbrikke. Teie ruuteris ei avata ühtegi porti ja teie otsustate, kas telefon tohib teel olles juhtida, Steami sisse logida ja logi näha või ainult vaadata.
- **Päris iPhone’is proovitud:** tee läbi Cloudflare’i töötab mobiilse andmesidega, ka siis, kui arvuti ja telefon on kumbki oma VPN-is (Proton VPN). VPN võib mõlemas seadmes sisse jääda.
- **Üks kaart kahe asemel:** Wi-Fi kodus ja Cloudflare teel olles seisavad nüüd koos, lihtsamate selgitustega. Kui postkast on seadistatud, kaovad selle seadistamise sammud.
- **Aadress jääb:** QR-koodis olev aadress jäetakse meelde. Muud kasutatakse alles pärast teie kinnitust. Juba seotud telefone see ei puuduta.
- **Millist teed see kasutab?** Kaart näitab, kas teie telefon on praegu ühendatud Wi-Fi, Tailscale’i või Cloudflare’i kaudu või millal see viimati seal oli. Kõigis kolmes arvuti aknas.
- Tavaliselt jätate selle nii, nagu on. Teist aadressi on vaja ainult Tailscale'i või teise võrgu jaoks ja programm küsib enne muutmist. Cloudflare'i selles loendis pole, sest selle tee leiab telefon ise. (2.2.3)

### Telefoni sidumine ükskõik kust (2.7.2)

- **Koduvõrku pole vaja:** *Sätted → Kaugjuhtimine telefonist → Kodus ja teel olles* näitab QR-koodi. Skannige see telefonirakendusega mobiilse andmesidega, mõnes teises Wi-Fi-võrgus või sisselülitatud VPN-iga. Seni pidi telefon olema üks kord samas Wi-Fi-võrgus.
- **Kutse, mitte peavõti:** QR-kood laseb 10 minuti jooksul sisse ühe telefoni ega oska midagi muud. Mõlemad arvud on seatavad. Ühist sidumiskoodi selles pole. Telefon saab kohe oma võtme, nii et saate sellele õigusi anda ja selle välja logida nagu iga teise.
- **VPN-i nimetatakse nimepidi:** kui arvuti ei vasta ja VPN on sees, ütleb telefonirakendus seda nüüd ja seda, mis aitab, mitte ainult „pole kättesaadav“.
- **Mida selleks vaja on:** postkasti teie enda Cloudflare’i kontol. Arvuti ütleb, kui teie oma on liiga vana ja tuleb veel kord seadistada.

### Telefon saab teise telefoni kaasa võtta (2.8.8)

- **Keegi ei pea arvuti juures olema:** administraatori õigustega telefon näitab QR-koodi jaotises *Halda telefone → Seo veel üks telefon*. Teine telefon skannib selle või saadate selle lingina. See töötab kust tahes, teie enda Cloudflare’i postkasti kaudu.
- **Teie otsustate, mida uus tohib:** ainult vaadata või juhtida, kui kaua QR-kood kehtib ja mitu telefoni see sisse laseb. Administraatorit see kunagi ei tee; seda teete pärast loendis. Kui kutsuv telefon kaotab administraatori õigused, on selle QR-kood kohe kehtetu.
- **Mida selleks vaja on:** seda versiooni arvutis ja administraatori telefonis ning postkasti. Uus telefon vajab versiooni 2.7.2 või uuemat.

### Telefonide loend: kui vana on Androidi turvavärskendus? (2.9.4)

- **Androidi telefoni tegelik vanus:** Pixelid ütlevad alati ainult „Android 17“, ka pärast suuri värskendusi. Seotud telefonide loend arvutis näitab nüüd ka turvavärskenduse kuupäeva. Telefonirakendus saadab selle ainult teie arvutisse, ja uuesti pärast iga värskendust.
- **Hilinejad paistavad silma:** kui värskendus on üle 90 päeva vana, ilmub selle kõrvale ⚠. Päevade arvu saate määrata („Märgi turvavärskendused, mis on vanemad kui nii mitu päeva“) või kuupäeva välja lülitada („Näita Androidi telefonide turvavärskenduse kuupäeva“), mõlemad jaotises *Kaugjuhtimine telefonist → Täpsemalt*. Seda versiooni vajab ka rakendus telefonis.

### Teine tee: Tailscale (VPN)

Installige [Tailscale](https://tailscale.com/) arvutisse ja telefoni ning kasutage aadressi, mille juures on *Tailscale* (100.x.x.x). Ärge avage ruuteris porti.

**Proton VPN ja teised siin ei aita:** need viivad telefoni internetti, mitte teie enda seadmete juurde, ja Androidis käib korraga ainult üks VPN. Tailscale (isiklikuks kasutuseks tasuta) ühendab teie enda seadmed otse ja krüptitult.

Arendajatele: API on kirjeldatud failis [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Väike pidu, kui teie kogu mänguaeg eesmärgini jõuab, arvutis ja telefonis (3.0.7)

- **20 000 tundi juhtub ainult üks kord:** kui teie kogu mänguaeg eesmärgini jõuab, ütlevad arvuti ja telefonirakendus seda. Iga eesmärki tähistatakse täpselt üks kord, ka pärast taaskäivitust. Kui ületasite selle kuni 7 päeva enne seda värskendust, peetakse pidu tagantjärele.
- **See ei jää jalgu:** väike teade nupuga „Näita pilti“, ei midagi enamat. See ootab, kuni te ise mängite, ja öösel hommikuni.
- **Pilt jagamiseks:** teie tunnid, päevad ilma pausita, kuupäev ja mängude arv, laiana, ruudukujulisena või püstisena. Arvutis salvestate või kopeerite selle, telefonis jagate. Kuni te seda ei tee, jääb see teie seadmesse. Kõik täidetud eesmärgid hoitakse alles lehel *Täidetud eesmärgid*.
