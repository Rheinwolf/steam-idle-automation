# Unelte suplimentare

Pe lângă idle, programul aduce o mică trusă de unelte. Cea mai mare parte este în **⚙ Setări** sau în fila **🎁 Pachete gratuite**.

## 🃏 Cartonașe de schimb (0.7.1)
Ține în idle jocurile care mai au cartonașe de dat și îți verifică pagina cu insigne la fiecare 20 de minute (`cards_check_minutes`). Implicit 4 jocuri deodată (`cards_parallel`). Are nevoie de conectarea de la Pachete gratuite.

1.6.1: **Adună cartonașe în ordinea ta:** șapte ordini (cele mai puține cartonașe rămase, cele mai puțin jucate, aleatoriu …) și o încălzire opțională, care rulează întâi multe jocuri în paralel, până când pot pica cartonașele lor.

### Toate cartonașele rămase dintr-un singur tur, cu mesaj când sosește un cartonaș (3.0.4)

- **Unul după altul:** butonul „Cartonașe de schimb” de lângă lista timpului de joc trece prin toate jocurile care mai au cartonașe. Jocurile sub 3 ore se încălzesc întâi împreună, apoi fiecare rulează singur până la ultimul cartonaș, se închide și pornește următorul. Cu mai multe jocuri deodată, Steam nu dă aproape niciun cartonaș.
- **Vezi când a sosit un cartonaș:** fiecare joc arată câte cartonașe mai are și cam când vine următorul. O listă păstrează ce a sosit, cu nume și oră, iar telefonul tău primește un mesaj: la fiecare cartonaș, la fiecare joc terminat, doar la final sau niciodată. Aplicația de telefon are o pagină pentru asta, care și pornește și oprește turul.
- **Timpul de joc și realizările așteaptă între timp** și apoi continuă singure, așa că în acest răstimp nu adună ore. Dacă nu vrei asta, oprește „Pune între timp pe pauză Timpul de joc și Realizările”; atunci cartonașele vin mai încet.
- **Valorile tale rămân:** dacă schimbaseși înainte numărul de jocuri sau încălzirea, este ales „Propriile mele valori”. Toți ceilalți primesc „Dintr-un singur tur (recomandat)” în loc de patru jocuri deodată.

### Paznicul cartonașelor (3.3.1)

- Un joc nou aduce adesea și cartonașe de schimb, iar nimeni nu le adună până când cineva nu apasă pornire. Paznicul cartonașelor citește pagina insignelor tale la fiecare câteva ore și pornește singur adunarea. Are nevoie de autentificarea web (sessionid și steamLoginSecure). Dacă îl oprești manual, jocurile acelea sunt lăsate în pace până apar alte cartonașe.
- **Oprit până îl vrei:** alege cât de des se uită, dacă adună sau doar îți spune, dacă contează toate cartonașele rămase sau doar cele noi, câte trebuie să aștepte și dacă timpul de joc care rulează are întâietate.
- Cartonașele au nevoie de peste două ore de joc, iar asta pune capăt dreptului la rambursare. Cu protecția rambursării activată, paznicul așteaptă; pornirea manuală ia mereu toate jocurile.
- **Și pe Android și iPhone:** pagina cartonașelor de schimb spune când s-a uitat PC-ul ultima dată, când se uită din nou și de ce așteaptă. Sunt acolo și toate setările.

## 🛒 Inventar și piață (1.6.1)
- **Inventar și piață** (lângă cartonașele de schimb): toate obiectele tale Steam cu cea mai ieftină ofertă, cât primești după taxele Steam, valoarea lor în geme și dacă aduce mai mult vânzarea sau gemele. Insignele arată ce cartonașe lipsesc și cât costă. Propriile oferte sunt comparate cu cea mai ieftină.
- **Cartonașele lipsă la botul de schimb:** lista insignelor arată ce cartonașe lipsă are pe stoc botul SteamCardExchange. Deschide un set și fiecare cartonaș lipsă își arată stocul și prețul în credite. Este doar afișat și legat printr-un link, aplicația nu trimite niciodată o ofertă de schimb. O singură cerere acoperă toate jocurile și este păstrată 6 ore. Rulează doar când o ceri tu, fără conectare și fără date de cont. Filtrul, limitele și căutarea automată sunt reglabile (`market_trade_*`). (1.9.1)
- **Vânzare doar după acordul tău:** este oprită până o permiți tu. Apoi vezi lista exactă cu prețuri și o confirmi, iar Steam mai întreabă o dată în propria aplicație de telefon. Un exemplar din fiecare obiect și toate cartonașele înfoliate rămân, obiectele scumpe sunt oferite doar câte unul, există o limită zilnică, iar o vânzare al cărei răspuns s-a pierdut nu este repetată niciodată.
- **Reglabil:** regula de preț, prețul minim, pauze, limite și altele (`market_*`, `cards_order`, `cards_warmup_*` în `config.json`). Testat cu date de probă, nu încă și cu o vânzare adevărată pe Steam.

### Mai mult pentru cartonașe și piață (1.8.9)
- **Cel mai mare ordin de cumpărare:** inventarul arată cât ar plăti cineva chiar acum pentru un obiect. *Vinde către ordine de cumpărare* vinde imediat la acel preț, dar numai de la o parte din cea mai ieftină ofertă pe care o setezi tu (implicit 70 %).
- **Prețuri noi pentru propriile oferte:** programul calculează prețuri noi după regula ta de preț și arată noul și vechiul unul lângă altul. Se schimbă doar ce confirmi. Tu setezi cât poate scădea un preț, de la ce vechime și de la ce diferență este atins.
- **Pachete cu cartonașe:** o filă nouă arată pentru ce jocuri poți face pachete, câte geme costă și dacă merită. Fă și deschide pachete chiar acolo, după o previzualizare și acordul tău. Pentru că niciuna nu poate fi anulată, ambele sunt oprite până le permiți tu.
- **Testat doar cu date de probă:** nimic din toate acestea nu a fost încercat încă pe un cont Steam adevărat. Începe cu un singur obiect ieftin.
- **„Nu ești conectat”, deși ești:** Steam dă o autentificare separată pentru paginile comunității. Programul o ia acum singur prin fereastra lui de conectare; înainte trimitea autentificarea magazinului, pe care Steam o refuză acolo. Adunarea de cartonașe și numărul de obiecte gratuite la reduceri din ajutorul pentru evenimente aveau aceeași cauză. Dacă programul nu are încă o fereastră de conectare salvată, conectează-te încă o dată.

### Inventarul ca pagină proprie (1.9.3)
- **Totul într-o singură listă:** pagina nouă *Inventar* din fereastra principală arată împreună toate inventarele tale Steam: cartonașe, fundaluri, emoticoane, pachete cu cartonașe și obiectele jocurilor tale. Fiecare cu valoarea lui după taxele Steam, ca listă sau adunat pe jocuri, cu filtre după joc, fel, stare și preț.
- **Golește tot:** *Vinde tot ce este afișat* oferă tot ce lasă filtrul tău. Înainte vezi fiecare obiect, numărul de bucăți și cât primești după taxe; fără acordul tău nu se vinde nimic. În funcție de cont, Steam vrea apoi ca fiecare ofertă să fie confirmată în aplicația lui de telefon. Programul îți spune asta, dar nu o poate face în locul tău.
- **Favoritele rămân în siguranță:** *Protejează / anulează protecția* ferește un obiect de a fi vândut, transformat în geme sau deschis. *Nu vinde niciodată obiecte din acest joc* lasă deoparte un joc întreg. Obiectele peste un preț setat de tine (implicit 2) sunt oferite doar câte unul.
- **Reguli proprii:** prețul minim, exemplarele care rămân, felurile, limitele zilnice, pauzele, coloanele și dublul clic se setează direct pe pagină. Fereastra pieței își păstrează propriile reguli, mai prudente. Lista poate fi salvată ca fișier CSV.
- **Testat doar cu date de probă:** nimic din toate acestea nu a fost încercat încă pe un cont Steam adevărat. Începe cu un singur obiect ieftin.

### Istoricul de preț al întregii piețe (2.4.4)
- **„Istoricul de preț al întregii piețe” (implicit oprit):** Încarcă prețurile pe care le-a avut de la început fiecare dintre cele aproximativ 460.000 de obiecte: întâi propriile tale obiecte, încet și fără autentificarea ta. Asta durează cam șase până la șapte săptămâni de rulare și ocupă aproximativ o jumătate de gigabyte; programul le calculează pe ambele înainte să înceapă. Continuă după fiecare repornire, poate fi pus pe pauză și așteaptă cât timp se încarcă inventarul tău sau lista pieței. Cuprinderea, ordinea, intervalul de timp, ritmul și mărimea sunt opțiuni.
- **„Cât de des se actualizează”:** Propriile obiecte (zilnic) și toată piața (la fiecare 7 zile, înainte 30) au acum fiecare câte un interval, de la zilnic la anual sau doar manual. Înainte ca toată piața să fie încărcată zilnic, programul te avertizează cu numere: aproximativ 14 GB descărcați pe lună.
- **Încărcat o dată, continuat gratis:** După aceea, fiecare actualizare a listei pieței adaugă prețul nou. Vederea pieței are o coloană de 30 de zile, iar un grafic se deschide fără să mai întrebe Steam.

### Schimbă cu prietenii cartonașele în plus (2.6.5)
- **„Schimburi de cartonașe” în inventar:** Aplicația compară cartonașele tale în plus cu inventarele publice ale prietenilor și listează schimburi unu la unu, mereu din același joc și de același fel. Poți adăuga și alți oameni cu linkul lor de schimb.
- **Doar se uită:** Aplicația nu trimite, nu acceptă și nu confirmă niciodată o ofertă. Arată lista exactă și deschide pagina de schimb Steam în browserul tău; tu alcătuiești oferta, o trimiți și o confirmi. Un mesaj pentru chat este gata de copiat.
- **„Schimbă cartonașe” în setări:** Ce poate primi fiecare dintre voi, câte exemplare rămân, cartonașe înfoliate, insigne terminate, limită de preț, jocuri sărite și pauza dintre două inventare. Într-o fereastră îngustă, inventarul arată acum o listă în loc de file tăiate.

### O listă de urmărire cu alarmă de preț pentru piața Steam (2.6.1)
- **„Listă de urmărire” în inventar:** Pune obiecte pe ea cu clic dreapta, din inventarul tău sau din toată piața, ori prin linkul unei pagini de piață. Pentru fiecare alegi un preț dorit minim și unul maxim, o creștere sau o scădere în procente, intervalul de timp și propriul ritm de verificare.
- **Doar îți spune:** Alarma nu cumpără și nu vinde niciodată nimic și întreabă Steam fără autentificarea ta. Sună o dată, este din nou pregătită când prețul s-a întors și ajunge pe PC și pe telefon. În orele de liniște așteaptă până trec.
- **„Alarmă de preț” în setări:** Cât de des verifică, ce preț contează, câte verificări la rând îi trebuie, mementouri, ore de liniște și pauza dintre două întrebări. La încărcare mare încetinește singură.

### Inventarul ține minte totul (2.3.8)
- **Conținutul și prețurile rămân:** Pagina Inventar se deschide imediat cu ce știa ultima dată, chiar și offline sau fără conectare. Prețurile vechi se fac gri în loc să dispară. Niciodată nu se vinde ceva la un preț vechi; întâi este întrebat din nou Steam.
- **„Istoric de preț”:** Clic dreapta pe un obiect pentru graficul lui cu bucățile vândute, o coloană cu tendința pe 30 de zile și export ca CSV. „Valoarea în timp” arată cât a valorat inventarul tău zi după zi.
- **„Toată piața” (implicit oprit):** Pune în cache aproximativ 460.000 de obiecte cu preț și oferte și le face căutabile. Întreabă încet și fără autentificarea ta, își ține minte locul și poate fi pusă pe pauză. Toate limitele sunt opțiuni.

### Un jurnal de bord pentru inventar (2.4.0)
- **Fiecare obiect are un istoric (implicit oprit):** Odată pornit, fiecare citire a inventarului notează cu dată și oră ce este nou, dispărut, mai mult, mai puțin, mai scump sau mai ieftin. Un joc al cărui inventar nu este dat de Steam nu este socotit dispărut. Timpul dinainte de pornire nu poate fi recuperat.
- **„Istoric”:** O vedere nouă listează toate schimbările; „Ce era acolo într-o zi” arată ce aveai în oricare zi și cât valora atunci. Dă clic dreapta pe un obiect și alege „Număr și preț în timp” pentru graficul, lista și exportul lui CSV.
- **Tu alegi cât timp:** 3, 7, 14 sau 30 de zile, 3 sau 6 luni, 1 an, totul sau propriul tău număr de zile; pentru toate obiectele sau pentru unul singur. Un timp mai scurt întreabă înainte să fie șterse intrări mai vechi. Inventarul poate fi citit singur la fiecare 24 de ore, ca să nu scape nicio zi.
- **Graficele** de prețuri și valoare oferă acum și 3, 7 și 14 zile și 6 luni.

### Vinde tot inventarul în ritmul tău (3.2.5)

- **Tu stabilești ritmul:** înainte să înceapă o vânzare, previzualizarea întreabă cât de des se pune în vânzare un obiect: la fiecare 5, 10, 15, 30 sau 60 de secunde sau orice număr de la 2 secunde la 1 oră (implicit 10). Arată imediat cât durează totul și când este gata.
- **Ca Steam Guard să țină pasul:** dacă vrei, fă o pauză mai lungă după un număr de obiecte, așteaptă cât timp prea multe oferte sunt încă neconfirmate și alege ordinea (ca în listă, întâi cele mai scumpe sau cele mai ieftine, joc cu joc). Confirmarea rămâne la tine, în aplicația Steam.
- **Pauză oricând:** o bară arată ce este pus în vânzare, când urmează obiectul următor și cât mai durează. Poți pune pauză, continua, opri sau schimba ritmul la mijloc. Ce este deja pus în vânzare rămâne pus în vânzare.
- **Android și iPhone:** cât timp PC-ul vinde, pagina de pornire arată același lucru, cu pauză, oprire și ritm. Telefonul nu începe niciodată o vânzare și nu confirmă niciodată una.

## 🧩 Cumpără cartonașele lipsă (3.2.7)
Calculează câte bucăți din fiecare cartonaș îți mai trebuie până la nivelul de insignă ales și deschide pagina Steam cu numerele potrivite deja completate. Acolo apeși tu butonul; programul nu cumpără niciodată nimic.

- **Numărul potrivit din fiecare cartonaș:** pentru o insignă de nivel 5 îți trebuie câte cinci din fiecare. Cu 5 din 10 cartonașe primești câte cinci din fiecare care lipsește și câte patru din fiecare pe care îl ai deja. Dublurile și nivelurile pe care insigna ta le are deja se scad.
- **Un set sau multe deodată:** alege seturile de mână sau ia propunerea, de exemplu doar seturile pe care le-ai început, doar jocurile cu un anumit număr de ore, doar atâtea seturi sau doar până la un buget. Seturile cu un singur cartonaș foarte scump pot fi lăsate deoparte.
- Verifică prețurile pe Steam și apasă butonul acolo. Steam plasează ordine de cumpărare și are nevoie de destui bani în Portofelul Steam. Cartonașele cumpărate nu pot fi vândute sau schimbate timp de o săptămână. Ordinele de cumpărare încă deschise nu sunt socotite aici.
- **Unde se găsește:** butonul „Cumpără cartonașele lipsă” din inventar, dintre instrumentele gratuite și din fereastra *Inventar, insigne și piață*. „În coș, pe Steam” deschide pagina Steam cu totul completat; dacă nu încape pe o pagină, paginile urmează una după alta.
- **Și pe Android și iPhone:** „Cumpără cartonașele lipsă” în statistici și pe pagina cartonașelor de schimb. Socotelile le face PC-ul, telefonul deschide pagina Steam în browserul lui, unde trebuie să fii autentificat.
- **Toate, nu doar primele zece:** PC-ul citește acum treptat prețurile tuturor seturilor potrivite, fie că telefonul este deschis sau nu. Întreabă Steam destul de încet, așa că o listă lungă durează câteva ore. După o repornire continuă de unde a rămas. (3.9.8)
- **Un preț vechi rămâne vizibil, cu data lui:** înainte dispărea după șase ore și devenea din nou „preț necunoscut”. Coșul tot nu este umplut niciodată după prețuri vechi; PC-ul întreabă mai întâi din nou Steam. (3.9.8)
- **Vezi cât a ajuns:** PC-ul și telefonul arată, de exemplu, „120 din 507” și spun de ce lipsește încă un preț. (3.9.8)
- **Întâi ce este deja început:** lista arată acum doar ce îi lipsește următoarei insigne din fiecare set, așa că din 22 de cartonașe pe set rămân doar câteva. Calculul până la nivelul de insignă ales este la o atingere distanță. (4.0.1)
- **Sortează cum vrei:** cele mai puține cartonașe lipsă, cele mai ieftine, cele mai jucate sau după nume, acum și pe telefon. (4.0.1)
- **Ce aduce:** pagina spune câte insigne și cam câți bani cere următorul nivel Steam și câte XP dau împreună toate seturile deschise. Seturile complete și cartonașele care mai pot pica gratuit sunt numărate separat. (4.0.1)

## 🏅 Nivelul tău Steam și cel mai ieftin drum în sus (3.3.5)

- **Unde ești:** fereastra „Nivel Steam” din fila Pachete gratuite îți arată nivelul, XP-ul și cât lipsește. Spune și de unde vine XP-ul tău și ce îți aduce un nivel mai mare: mai mult loc în lista de prieteni, o vitrină nouă la fiecare zece niveluri și pachete cu cartonașe mai des.
- **Cel mai ieftin drum în sus:** alege nivelul următor, următorul multiplu de zece sau un nivel al tău. Programul ia insignele ale căror cartonașe lipsă costă cel mai puțin, pune în față pe cele pe care le poți face gratuit din cartonașele pe care le ai deja și adună prețul.
- **Regulile tale:** o limită de preț pentru un nivel de insignă și una pentru toate la un loc, cât de sus poate urca o insignă, cu sau fără cartonașe înfoliate. Jocurile din care încă îți mai cad cartonașe sunt lăsate deoparte dacă nu le vrei incluse.
- **Nimic nu se cumpără singur:** se deschide pagina Steam cu cartonașele lipsă, iar butonul îl apeși tu acolo. Înainte de cumpărătura următoare setul este citit din nou, așa că nimic nu se cumpără de două ori.
- **Și pe Android și iPhone:** pagina „Nivel Steam” din bibliotecă arată nivelul, obiectivul și lista. Telefoanele care au voie să controleze PC-ul îl pot pune să întrebe din nou Steam și să caute seturi mai ieftine. Pe PC alegi ce telefoane o văd.
- Are nevoie de cheia ta Steam Web API și de un profil public, iar pentru drumul cu cartonașe de autentificarea ta pe site-ul Steam. Dacă vrei, programul se uită regulat și îți spune despre fiecare nivel nou; oprit până îl pornești tu.
- **Gata cu lista goală și fără o vorbă (3.7.5):** dacă drumul spre nivelul următor nu oferă nimic, aplicația pentru PC și cea de telefon spun acum de ce și ce ajută, de exemplu pentru că insignele tale sunt gata sau pentru că unele jocuri mai dau cartonașe gratuite. Dacă Steam își reface din nou pagina, o spun și pe asta.

## 🩺 Verificarea Steam observă când Steam schimbă ceva (3.3.7)

- **Ce face:** uneori Steam își reconstruiește paginile fără să spună o vorbă și atunci o listă din acest program rămâne goală. Fereastra „Verificare Steam” din fila Pachete gratuite îi pune Steam cele 26 de întrebări pe care programul le pune și altfel și arată pentru fiecare dacă răspunsul este cel așteptat și cine are nevoie de el.
- **Îți spune ce nu merge de fapt:** a schimbat Steam ceva, ți-a expirat autentificarea, nu este acceptată cheia ta Web API, este profilul tău privat sau este Steam căzut pentru o clipă? Fiecare rând are o explicație pe înțeles și ce poți face.
- **Un raport de copiat:** un buton copiază rezultatul ca text, ca o reparație să poată începe din locul potrivit. Nu conține nicio cheie, niciun nume de cont și nimic din răspunsurile tale.
- **Singură, dacă vrei:** programul se uită regulat și îți spune când Steam răspunde altfel și din nou când merge iar. Vorbește abia când o a doua verificare găsește același lucru, așa că un sughiț scurt trece neobservat. Oprit până îl pornești tu.
- **Și pe Android și iPhone:** pagina „Verificare Steam” din bibliotecă arată fiecare rând, întâi ce are nevoie de atenție. Telefoanele care au voie să controleze PC-ul pot porni o verificare. Pe PC alegi ce telefoane o văd.
- Doar citește: nimic nu se cumpără, nu se vinde și nu se schimbă. Întrebările care au nevoie de cheia sau de autentificarea ta sunt sărite când nu există, iar pe fiecare o poți debifa.

## 💖 Listă de dorințe și alarmă de oferte (0.7.5)
*Listă de dorințe …* din fila Pachete gratuite: lista ta de dorințe cu prețurile de azi, reducerile și sfârșitul ofertei. **Alarma de oferte** verifică la fiecare N ore (`wishlist_check_hours`) și scrie un rând în jurnal când un joc ajunge la reducerea ta minimă (`wishlist_min_discount`, implicit 50 %) sau la limita de preț (`wishlist_max_price`). Fiecare preț este anunțat o singură dată.

### Prețuri dorite pentru lista ta de dorințe (3.3.3)

- **Spune-ți prețul:** fiecare joc de pe lista ta de dorințe poate primi un preț propriu, o reducere minimă sau „doar la cel mai mic preț al lui”. Când este îndeplinit, afli. Toate celelalte jocuri urmează regulile tale generale, iar anumite jocuri pot fi puse pe mut.
- **Chiar este ieftin?** Lista arată cel mai mic preț lângă prețul de azi. Cu propria ta cheie gratuită IsThereAnyDeal este cel mai mic preț cerut vreodată de Steam; fără ea, programul folosește prețurile pe care le-a văzut el însuși.
- **Anunțat o dată și la timp:** un mesaj pe PC, pe telefon și, dacă vrei, pe Discord și altele, fiecare ofertă o singură dată. La cerere primești și un memento cu câteva ore înainte să se termine o ofertă. Până acum exista doar un rând în jurnal. Programul nu cumpără niciodată nimic.
- **Și pe Android și iPhone:** pagina „Listă de dorințe și alarmă de oferte” din bibliotecă arată prețurile, cele mai mici prețuri și când se termină o ofertă, cu căutare și filtre. Telefoanele care au voie să controleze PC-ul pot stabili acolo prețuri dorite. Pe PC alegi ce telefoane văd lista, iar telefonul nu păstrează nimic.

## 📅 Calendarul lansărilor (2.8.1)
Arată când apar jocurile din lista ta de dorințe Steam și îți spune înainte să se întâmple. La unele jocuri Steam spune ziua exactă, la altele doar o lună, un trimestru sau un an; acelea stau sub lună, pentru că acest calendar nu inventează niciodată o zi. Nu este nevoie de autentificare, dar lista de dorințe trebuie să fie publică sau să fie introdusă o cheie Web API.

- **Lista ta de dorințe ca un calendar:** *Pachete gratuite → Calendarul lansărilor* arată fiecare joc în ziua în care apare, cu imaginea lui, lună de lună sau ca listă cu numărătoare inversă. Un clic deschide pagina din magazin.
- **Te anunță la timp:** primești un mesaj cu o zi înainte, când un joc a apărut, când se anunță o dată și când se mută. Pe PC, pe telefon și, dacă vrei, pe Discord și altele. Anumite jocuri pot fi puse pe mut.
- **Nu inventează niciodată o zi:** dacă Steam spune doar o lună, un trimestru sau un an, jocul stă sub lună, nu într-o zi născocită.
- **Ia-l cu tine:** toate zilele exacte se pot salva ca fișier calendar pentru Google Calendar, Outlook sau telefon. Nu este nevoie de autentificare, dar lista de dorințe trebuie să fie publică sau trebuie introdusă o cheie Web API.

## 📰 Știri despre jocurile tale (3.2.4)
Note de actualizare și știri de la creatorii jocurilor tale, așa cum le publică Steam. Nu e nevoie de autentificare și nici de cheie. Steam este întrebat joc cu joc: des pentru ce joci, rar pentru rest.

- **O singură listă pentru toate jocurile tale:** butonul „Știri despre jocurile tale” de pe pagina *Statistici* arată notele de actualizare și anunțurile jocurilor pe care le ai, întâi cele mai noi. Doar note de actualizare, doar necitite, doar jocuri cu stea sau o căutare. Citești textul direct în aplicație, în limba ta acolo unde creatorii l-au tradus. Un clic dreapta pe un joc care rulează deschide noutățile lui.
- **Te anunță când vrei:** dă o stea jocurilor preferate și primești un mesaj când apare ceva nou, pe PC, pe telefon și, dacă vrei, pe Discord și altele. Mai multe postări sunt strânse într-un singur mesaj.
- **Blând cu Steam:** fără autentificare și fără cheie. Aplicația întreabă joc cu joc, de cel mult 240 de ori pe oră: des pentru ce joci, rar pentru rest. Cu o bibliotecă mare durează o zi sau două până când fiecare joc a fost întrebat o dată. Cât de des și pentru ce jocuri se poate regla.
- **Android și iPhone:** aceeași listă se deschide de pe pagina *Bibliotecă* a aplicației, iar pagina fiecărui joc duce la noutățile lui. Ce citești pe un dispozitiv este citit pe toate.

## 🔑 Activează chei (0.7.4)
Lipește multe chei Steam deodată; programul le activează una câte una și respectă limita Steam. Lista rezultatelor (`keys_redeemed.json`) păstrează cheile doar **mascate**.

## 💾 Salvări (0.7.8)
Listează fiecare joc cu salvări Steam Cloud de pe acest PC. Copiază jocurile alese sau pe toate ca ZIP, păstrează cele mai noi N pe joc (`savegame_keep`), restaurează orice copie. Înainte de fiecare restaurare sunt copiate întâi fișierele actuale. Ca să muți salvările pe alt PC: copiază folderul cu copii, alege-l acolo, restaurează.

**Locuri de salvare dincolo de Steam Cloud (1.3.9):** cu baza de date Ludusavi (manifest deschis, descărcat la cerere, ținut în cache, actualizat săptămânal prin ETag) fereastra găsește și salvările din AppData, Documente, folderul jocului și registru. Fiecare loc este notat portabil (`<winAppData>/…`), așa că o restaurare merge și pe alt PC. Opțiuni: ce jocuri, locuri de salvări/configurări, alte sisteme, Proton, registru, frâne de siguranță, alte foldere de jocuri – vedere de bază plus „Avansat”. Licență: Ludusavi Manifest MIT, date PCGamingWiki CC BY-NC-SA 3.0.

**Editor de salvări (1.4.1):** *✏ Editează salvarea…* deschide fișierele de salvare ale jocului ales și schimbă valori separate: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs din registru și salvări comprimate cu gzip/zlib în propriul lor format, tot restul ca hex (caută numere și text, modifică octeți). Sunt scrise doar valorile schimbate, restul rămâne octet cu octet. Înainte de fiecare salvare fișierul este copiat în `savegames/editor/<AppID>/` (*Anulează* îl aduce înapoi); dacă între timp jocul a schimbat fișierul, nu este scris nimic. Închide întâi jocul. 22 de opțiuni (`save_editor_*`).

**Filă principală nouă *💾 Salvări* (1.4.7):** fiecare joc din biblioteca ta într-o singură listă, alături de salvările găsite pe acest PC (folderele Steam Cloud și locurile Ludusavi): sursă, fișiere, mărime, ultima schimbare și copiile făcute până acum. Caută după nume sau AppID, arată toate jocurile, doar pe cele cu salvări sau doar pe cele fără și sortează după nume, ultima schimbare, mărime sau AppID – indiferent ce este în idle. *✏ Editează salvarea…*, *💾 Fă acum o copie*, *📂 Deschide folderul* și *Arată locurile* lucrează pe jocul ales; *📄 Deschide orice fișier…* deschide o salvare pe care căutarea nu a găsit-o. Înainte, editorul de salvări era la patru clicuri adâncime, în *Setări → Extra → Salvări*. *✏ Editează salvarea…* deschide imediat editorul pentru acel joc, *🗂 Salvări …* deschide fereastra de copii cu jocul deja ales. Căutare automată la deschiderea filei, listarea salvărilor de la jocuri care nu sunt în bibliotecă, afișarea copiilor și ce face un dublu clic (editează, arată locurile, deschide folderul, fă o copie). Păstrate în `config.json` (`savetab_*`).

**Salvări în cuvinte simple, meniu de cheat-uri și moduri (1.5.7):**
- **Bani în loc de păsărească:** banii, experiența, prăjiturile sau globurile sunt arătate ca valori clare, cu butoane rapide (+1.000.000, ×10, Max) și cheat-uri gata făcute precum „repară tot” sau „toate abilitățile”. Primele jocuri: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Cheat-uri și text clar:** acest buton nou din fila Salvări listează și codurile, comenzile de consolă și opțiunile de lansare pe care le au chiar jocurile (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, 20 de jocuri cu totul) și pune la locul ei o salvare terminată (Tomb Raider 2013, Just Cause 2).
- **Moduri din propriul lor depozit GitHub:** instalate, actualizate și înlăturate cu un clic, primul fiind Buckshot Mod Menu. Un program de instalare este pornit doar când suma lui de control se potrivește cu cea anunțată de GitHub.
- **Doar offline:** jocurile online și cele cu antitrișare rămân blocate. Fiecare salvare este copiată înaintea unei schimbări și recitită după aceea. Valorile camioanelor au fost verificate cu salvări adevărate, dar nu încă și în jocul pornit. Opțiuni: `cheats_*` în `config.json`, inclusiv descrieri proprii de jocuri.

**Salvări ale jocurilor care nu sunt de la Steam, salvări din registru mai sigure (2.5.5):**
- **Jocuri din afara Steam:** Fila *Salvări* găsește acum și salvările jocurilor adăugate de tine în Steam și ale jocurilor din folderele pe care le numești. Le caută în baza de date Ludusavi (aproximativ 2.700 de jocuri care nu sunt pe Steam, plus cele care există și în altă parte).
- **Jocuri proprii:** Pentru tot ce nu știe nicio listă, scrie un nume și alege folderele sau fișierele. Copierea și restaurarea merg ca la orice alt joc. Unitățile întregi și folderele precum Documente sunt refuzate.
- **Salvările din registru, restaurate în siguranță:** Înaintea unei restaurări sunt copiate acum și cheile de registru actuale, iar întrebarea le listează. Se scriu doar cheile pe care baza de date le atribuie acestui joc; tot restul dintr-o copie rămâne pe dinafară. Dacă o parte a unei copii este stricată, nu se schimbă absolut nimic.
- **Fără valori pe jumătate:** jocurile Unity păstrează unele numere într-o formă neobișnuită, pe care copiile o tăiau înainte la jumătate. Acum sunt păstrate octet cu octet. Opțiuni noi: și cheile pentru toți utilizatorii, păstrează valorile mai noi sau restaurează exact, limită de mărime. Salvările din registru ale jocurilor care rulează prin Proton pe Linux nu sunt încă acoperite.

### Salvări puse singure la adăpost (3.3.4)

- **Joci, te oprești, este salvat:** când te oprești dintr-un joc, programul îi copiază salvările. Întâi le compară cu ultima copie de siguranță, așa că nimic nu se copiază de două ori dacă nu s-a schimbat nimic.
- **Face ordine după el:** rămân cinci copii automate pentru fiecare joc sau câte vrei tu. Poți stabili și o vârstă și o limită pentru spațiul ocupat. Cea mai nouă rămâne mereu, iar copiile făcute de mână nu sunt șterse niciodată astfel.
- **Regulile tale:** toate jocurile, doar unele sau toate în afară de câteva. Dacă vrei, face o copie și când pornește un joc sau la fiecare câteva minute cât joci. Butonul „Copiază ce s-a schimbat” o face imediat pentru toate jocurile. Afli doar când ceva nu merge, după fiecare copie sau niciodată.
- **Și pe Android și iPhone:** pagina „Salvări” din bibliotecă arată ce jocuri au copii de siguranță, de când și cât de mari. Telefoanele care au voie să controleze PC-ul pot porni acolo o copie. Niciun fișier nu ajunge vreodată pe telefon, iar copiile se pun la loc doar pe PC.
- Funcționează cât timp rulează programul, pentru jocurile pe care le pornești prin Steam. Pe Mac, Steam nu spune ce joc rulează, așa că acolo merge doar butonul. Oprit până îl pornești tu în setări.

## 💽 Spațiu pe disc și instalări (0.7.6)
Fiecare folder de bibliotecă Steam cu spațiul liber, fiecare joc instalat după mărime și data ultimei jucări, *Deschide folderul*, *Dezinstalează în Steam*. **Resturile** (cache de shadere, fișiere din Atelier, descărcări abandonate ale jocurilor dispărute) ajung doar în **coșul de reciclare** – niciodată șterse definitiv, niciodată un folder de joc.

### Ce jocuri pot pleca atunci când o unitate este plină (3.4.0)

- **Idle nu înseamnă joacă:** Steam scrie „jucat ultima dată: azi” la fiecare joc ținut în idle. Programul scade întâi propriul idle, ca să vezi ce nu ai mai atins cu adevărat de ani de zile.
- **Doar câte este nevoie:** spui câți GB ar trebui să fie liberi. Programul marchează exact atâtea jocuri cât trebuie, întâi cele mari pe care nu le-ai mai jucat de mult, și socotește înainte ce a uitat Steam să șteargă.
- **Dezinstalarea o face Steam:** tu alegi, Steam mai întreabă o dată pentru fiecare joc. Lista arată ce jocuri au o copie de siguranță a salvărilor, iar un buton le face întâi pe cele lipsă. Poți ține un joc în idle fără să îl instalezi.
- **Regulile tale:** avertizează sub un număr de GB sau sub un procent din unitate; propune întâi cele mai mari, cele nejucate de cel mai mult timp sau cele mai puțin jucate; jocurile jucate recent, noi și jucate des rămân; anumite jocuri și unități pot fi lăsate definitiv deoparte.
- **Și pe Android și iPhone:** pagina „Fă loc” din bibliotecă arată fiecare unitate și aceeași listă. Telefoanele care au voie să controleze PC-ul pot proteja un joc. De pe telefon nu se poate dezinstala nimic.
- Lista este în fereastra „Instalare și spațiu pe disc”, în fila „Fă loc”. Mesajul despre o unitate aproape plină este oprit până îl pornești tu, la „Fă loc pe unitățile pline” în setări. Se poate scădea doar idle-ul pe care l-a notat acest program.

## 🗂 Colecții ordonate (0.8.0, opțional)
Construiește colecții Steam suplimentare după regulile bifate de tine: gen, grupe de timp de joc, instalate, licențe gratuite, 100 % realizări. **Implicit nu se întâmplă nimic.** Colecțiile tale proprii nu sunt atinse niciodată – programul scrie doar colecții cu propriul lui prefix (`SIA · `). Steam trebuie să fie închis; întâi se face o copie, iar *Restaurează copia de siguranță* anulează totul.

### Colecții care se umplu singure după reguli (1.5.3)
- **„Toate demo-urile”, „toate cu 100 % realizări”, „tot ce are evaluarea 90 % sau mai bună”:** la *🏷 Fă ordine în colecții* fiecare regulă ține plină o colecție Steam – sau câte una pe gen, etichetă principală, evaluare, tip, an de lansare sau dezvoltator.
- **Șabloane și editor de reguli:** 16 reguli gata făcute la *Din șablon* sau ale tale din 28 de condiții (tip, gen, etichete, evaluare, realizări, timp de joc, preț, Steam Deck, colecții proprii …), legate prin „toate” sau „cel puțin una”. Mărimea minimă, „doar cele mai bune 20” și excepțiile sunt la *Avansat*; numărul jocurilor potrivite este arătat live.
- **Nimic fără previzualizare și copie:** previzualizarea numește fiecare joc care intră (＋) sau iese (−), se scriu doar colecțiile schimbate, iar copia de siguranță este comparată întâi cu originalul. Cât timp lipsesc date din magazin, scrierea este blocată. Propriile tale colecții nu sunt atinse niciodată.
- **În regulile de colecții (1.9.0):** timpul de parcurgere, partea din el pe care ai jucat-o, zilele de când ai jucat ultima dată și ProtonDB sunt condiții noi, așa că „verificat pentru Steam Deck și sub 10 ore” este o singură regulă. Printre șabloanele noi sunt *Stăpânit* (100 % realizări și jucat mai mult decât ține o parcurgere) și *Abandonate* (începute, neterminate și neatinse de luni de zile). ProtonDB este întrebat joc cu joc și doar pentru jocurile care trec de toate celelalte condiții. Răspunsurile sunt păstrate. Cât timp lipsește o evaluare, scrierea colecțiilor rămâne blocată, ca niciun joc să nu cadă din greșeală. Timpii de parcurgere vin de la IGDB cu propria ta cheie gratuită sau din timpii introduși de tine.

## 🧹 Resturi Steam
Șterge folderele `shadercache` goale și cheile de registru rămase orfane după jocurile dezinstalate (implicit pornit, `cleanup_steam_leftovers`). Butoanele *Curăță acum resturile Steam* și *Repornește Steam*.

## 👥 Conturi Steam (1.5.9)
- **Un clic în loc de conectare:** *Setări → Conturi Steam* arată conturile pe care Steam de pe acest PC le ține deja minte. Programul oprește ce rulează, închide Steam, pune celălalt cont și pornește Steam din nou. Parolele nu sunt niciodată citite, cerute sau păstrate.
- **Fiecare cont își păstrează lucrurile:** jocurile terminate, istoricul Pachetelor gratuite, setările de timp de joc și realizări, excluderile, cheia Web API și autentificarea la magazin țin de un singur cont și revin când te întorci. Tu alegi ce se ține separat. Dacă un program comută, celălalt îl urmează.
- **Nu se pierde nimic:** cele două setări Steam sunt copiate înaintea fiecărei comutări și puse la loc dacă ceva eșuează, o comutare întreruptă de o prăbușire este încheiată la următoarea pornire, iar după aceea programul verifică cine s-a conectat cu adevărat.
- **După comutare** nu pornește implicit nimic; dacă vrei, ce rula înainte sau ce a rulat ultima dată pe acel cont. La *Avansat*: timpi de așteptare, numărul de copii, mod offline, pornește Steam minimizat, arată numele de conectare (`account_*` în `config.json`).
- Adaugă un cont: în Steam alege „Schimbă contul” (nu „Deconectare”), autentifică-te o dată și bifează „Ține-mă minte”.

## 🎪 Evenimente Steam (1.6.2)
- **Ce se întâmplă și ce a mai rămas:** *Setări → Evenimente Steam* arată reducerile Steam de acum, câte dintre obiectele lor gratuite ai deja, ce s-a făcut azi și datele următoarelor reduceri, festivaluri și Next Fest.
- **Întâi un memento:** implicit programul doar te anunță, pe acest PC și pe telefon, iar fiecare mesaj vine o singură dată. Dacă îi dai voie, parcurge în fiecare zi lista ta de descoperiri, dar numai cât timp reducerile dau ceva pentru asta și cu o pauză după fiecare joc. Ia și abțibildul gratuit al zilei, dacă reducerile au unul.
- **Niciodată bani, puncte sau voturi:** nu se cumpără nimic, nu se cheltuiesc puncte, iar votul la Premiile Steam rămâne al tău. Jocurile din listă sunt socotite apoi ca văzute. Dacă Steam schimbă ceva, programul o spune și se oprește în loc să ghicească.
- **Multe opțiuni** la *Avansat*: care listă, câte pe zi, pauză, ora din zi, ce mesaje, cu câte zile înainte (`event_*` în `config.json`). Ambele programe împart progresul, deci nimic nu se face de două ori. Verificat cu un Steam simulat; pașii care au nevoie de autentificare nu au rulat încă pe un cont adevărat.
- Telefonul are nevoie de versiunea 1.6.2 a aplicației și arată mesajul în limba programului de pe PC. Ajutorul rulează în ferestrele ambelor programe, nu în modul server.

## 📸 Capturi de ecran și fișiere din Atelier într-o singură fereastră (1.6.3)
- **Fiecare captură de ecran de pe acest PC:** sortate pe jocuri, cu previzualizare, căutare, filtre și mărime. Numele jocurilor vin de pe PC-ul tău, deci merge și offline.
- **Ștergere cu plasă de siguranță:** Steam trebuie să fie închis, programul întreabă întâi, iar fiecare imagine intră într-un ZIP de siguranță. Un clic aduce totul înapoi, inclusiv intrarea din lista Steam.
- **Exportă și adaugă:** salvează imaginile ca ZIP sau folder cu nume ușor de citit sau pune propriile imagini PNG și JPG în lista de capturi Steam. Programul nu încarcă și nu publică nimic, asta o faci tu însuți în Steam.
- **Atelier:** fiecare obiect descărcat cu nume, mărime și stare: la zi, versiune mai nouă în așteptare, lipsă, scos din Atelier. Rămășițele jocurilor care nu mai sunt instalate merg la coșul de reciclare după o întrebare.
- **Opțiuni:** `shots_*` și `workshop_*` în `config.json`. Până acum testat doar cu foldere Steam inventate, nu cu unul adevărat.

### Capturi de ecran copiate automat în propriul tău folder (3.3.8)

- **Apasă F12, joacă mai departe, regăsește-o:** Steam ascunde capturile de ecran în foldere cu numere în loc de nume. Când te oprești din joc, programul pune o copie a fiecăreia noi în folderul tău, cu un nume citibil precum „Half-Life 2 2026-12-28 21-04-10.jpg” și câte un folder pentru fiecare joc.
- **Din mers, și o copie de siguranță în cloudul tău:** alege un folder pe care îl sincronizează Proton Drive, OneDrive sau alt serviciu, iar imaginile ajung și acolo. Programul însuși nu încarcă nimic.
- **Originalele rămân cum sunt:** folderul Steam este doar citit, iar în folderul tău nu se șterge și nu se înlocuiește niciodată nimic. O imagine care este deja acolo nu se copiază de două ori, iar o copie pe care o arunci nu se întoarce.
- **Regulile tale:** toate jocurile, doar unele sau toate în afară de câteva; sortate după joc, an sau lună; și imaginile pe care le ai deja sau doar cele noi. Programul lasă loc pe unitate, 1000 MB dacă nu alegi altceva, și vorbește doar când ceva nu merge.
- **Și pe Android și iPhone:** pagina „Capturi de ecran” din bibliotecă arată câte imagini are fiecare joc și câte au o copie. Telefoanele care au voie să controleze PC-ul pot cere copierea celor noi. Previzualizările mici de pe telefon sunt oprite până le permiți pe PC, pentru că în capturi se pot vedea chaturi sau nume.
- Funcționează cât timp rulează programul și este oprit până îl pornești tu, la „Copiază automat capturile de ecran” în setări sau în fereastra „Capturi de ecran și Atelier”. Imaginile jocurilor ascunse sunt lăsate deoparte dacă nu le vrei.

## 🖼️ Imaginile întregului magazin Steam în avans (1.7.4)
- **Tot magazinul pe discul tău:** o opțiune din Setări încarcă într-un singur fișier imaginile tuturor paginilor din magazinul Steam. Căutarea din magazin și Pachetele gratuite își arată atunci imaginile imediat, chiar și fără internet. Implicit oprit.
- **Știi mărimea înainte să începi:** programul încarcă câteva imagini adevărate și îți spune de cât loc și timp are nevoie restul. Măsurat în decembrie 2026 pentru tot magazinul: aproximativ 12 GB la mărime normală, 3 GB mici, 25 GB mari, mai multe ore în fundal.
- **Alegerea ta:** tot magazinul, doar biblioteca ta sau doar lista ta de dorințe; jocuri, DLC-uri, demo-uri și altele; mărimea imaginii, folderul, limita în GB, viteza și ora din zi (`spic_*`). Ia pauză cât timp joci tu.
- **Oprește și continuă:** pune pauză oricând, după o repornire continuă de unde s-a oprit. Ambele programe împart fișierul și nu încarcă niciodată aceeași imagine de două ori. Ștergerea întreabă mereu întâi.
- **Mai multă memorie pentru imagini:** 256 MB în loc de 64, până la 8 GB (`qt_pic_memory_mb`).

## 🗃️ Retrospectiva anului (1.9.8)
- **Dosarul de personal al PC-ului tău:** butonul *Retrospectiva anului* de pe pagina de statistici deschide un dosar cu cinci pagini: Fișă de pontaj, Ture, Sarcini, Distincții, Recomandare. Fiecare pagină poate fi salvată ca imagine.
- **Doar ce este dovedit:** numără rulările consemnate și timpii de deblocare de la Steam, nu estimează nimic și spune din ce zi încolo există date. La prima pornire citește rulări mai vechi din propriul jurnal al programului. Cu mai multe conturi Steam sare peste asta, pentru că jurnalul nu spune a cui a fost rularea.
- **Ambele programe o notează:** ce joc a rulat când și când a fost revendicat un pachet gratuit se păstrează acum pentru totdeauna într-un mic fișier pe an, în folderul de date (`play_history_2026.json`). Rămâne pe calculatorul tău.
- **Șase opțiuni:** de exemplu numărul de jocuri din listă, ascunderea numelor de jocuri sau propoziții simple în loc de cele cu o clipire din ochi.

**Steam Replay (2.6.8)**

- **O a șasea pagină, „Steam Replay”:** Retrospectiva anului arată acum și ce a numărat chiar Steam: ore, jocuri, realizări, zile la rând, ore pe lună și cele mai jucate jocuri, lângă ce a consemnat aplicația.
- **Nimic estimat:** Steam numără de la 1 ianuarie până la 14 decembrie pe toate dispozitivele tale, aplicația doar ce a pornit pe acest PC. Pagina o spune. Dacă Steam nu dă numere, îți zice de ce, iar un buton deschide Replay pe pagina Steam.
- **Notă sinceră:** Citirea a fost testată cu Replay-uri publice adevărate. Un Replay privat are nevoie de conectarea ta la Steam sau de cheia ta Web API; asta a fost testată până acum doar cu un Steam simulat.

## 🏆 O vitrină cu trofee pentru cele mai rare realizări ale tale (3.4.3)

- **Întâi cele mai rare:** Steam arată cât de rară este o realizare doar joc cu joc. „Vitrină cu trofee” pune realizările deblocate din toată biblioteca ta într-o singură listă, cu procentul de jucători care au fiecare realizare.
- **Puncte:** cu cât mai rară, cu atât mai multe: 1 punct pentru ce are toată lumea, 100 de puncte la 1 %, 1000 de puncte la 0,1 % și mai puțin. Vezi și câte ai până la 1 %, 5 %, 10 %, 25 % și 100 %.
- **Trei liste:** realizările, jocurile cu punctele lor și cu cea mai rară realizare și ce s-a adăugat de curând. Poți căuta în ele și le poți salva ca tabel CSV.
- **Fără ajutorul acestui program, dacă vrei:** comutatorul „Doar jocuri fără ajutorul acestui program” lasă deoparte orice joc în care a rulat modul Realizări. Ce rămâne ai câștigat cu adevărat.
- **Un mesaj pentru una rară, dacă vrei:** tu alegi de la câte procente și dacă pentru toate jocurile sau doar pentru cele fără ajutor. Oprit până îl pornești tu.
- **Și pe Android și iPhone:** pagina „Vitrină cu trofee” din bibliotecă arată aceleași liste și comutatorul. Telefonul nu păstrează nimic.
- O deschizi cu butonul „Vitrină cu trofee” de pe pagina „Statistici”. Are nevoie de cheia ta Web API, iar „Detaliile jocurilor” trebuie să fie publice pe Steam. O bibliotecă mare este întrebată puțin câte puțin, cu pauze; mai târziu doar jocurile cu realizări noi. Anumite jocuri și cele cu mii de realizări pot fi lăsate deoparte.

## 📚 Micșorează-ți mormanul rușinii (3.4.4)

- **Ce mai așteaptă:** „Mormanul rușinii” îți împarte toată biblioteca în aceste grupuri: Niciodată atins, În curs, Lăsat baltă, Terminat, Stăpânit, Abandonat, Nu se termină niciodată.
- **Contează doar ce ai jucat cu adevărat:** idle-ul se scade, iar realizările deblocate de acest program nu contează. Un joc cu 100 % pe care nu l-a jucat nimeni niciodată rămâne în morman.
- **Ce să termini mai departe:** jocurile în ordinea aleasă de tine, fiecare cu timpul rămas. Vezi și câte ore cere tot mormanul și când dispare în ritmul tău.
- **Cuvântul tău contează:** poți stabili manual starea și timpul de parcurgere ale unui joc, poți lăsa deoparte anumite jocuri și poți salva listele ca tabel CSV.
- **Mesaje doar dacă vrei:** când ai terminat un joc și, o dată pe săptămână sau pe lună, cum îi merge mormanului. Ambele sunt oprite până le pornești tu.
- **Și pe Android și iPhone:** pagina „Mormanul rușinii” din bibliotecă arată aceleași liste. Un telefon care are voie să controleze poate stabili și starea unui joc. Telefonul nu păstrează nimic.
- O deschizi cu butonul „Mormanul rușinii” de pe pagina „Statistici”. Pentru asta nu se întreabă nimic la Steam. Timpii de parcurgere vin de la IGDB cu propria ta cheie gratuită sau de la tine; fără ei, pagina arată totuși ce nu ai atins niciodată.

## 📥 Descărcările Steam dintr-o privire (3.4.6)

- **Ce se descarcă, ce așteaptă și de ce:** „Descărcări Steam” arată fiecare joc care nu este la zi, cu cât s-a descărcat, viteza și timpul rămas, și ține o listă cu ce s-a terminat.
- **Idle-ul nu îți mai blochează actualizările:** dacă nu permiți asta în Steam, Steam nu descarcă nimic cât timp rulează un joc, iar pentru Steam un joc în idle este un joc care rulează. Cu „Idle-ul face loc descărcărilor”, timpul de joc, realizările și cartonașele de schimb fac pauză până când s-a descărcat totul și apoi continuă singure. Oprit până îl pornești tu; butonul „Fă loc acum” o face o singură dată.
- **PC-ul rămâne treaz pentru asta:** nu adoarme înainte să termine Steam. Ce se întâmplă după aceea hotărăști tu la „Repausul PC-ului”; dacă vrei, și descărcările singure îl pot opri.
- **Mesaje doar dacă vrei:** pentru fiecare joc terminat sau o dată, când este totul gata, și când Steam ține pe loc o descărcare.
- **Și pe Android și iPhone:** pagina „Descărcări Steam” din bibliotecă arată același lucru. Un telefon care are voie să controleze poate pune idle-ul să facă loc sau să continue. Telefonul nu păstrează nimic.
- O deschizi cu butonul „Descărcări Steam” de pe pagina „Statistici”. Fișierele Steam sunt doar citite, setările lui nu sunt schimbate niciodată și pentru asta nu se întreabă nimic online la Steam. Cât de fidel urmărește depinde de cât de des își scrie Steam fișierele.

## 🪦 Vezi care dintre jocurile tale nu se mai pot cumpăra (3.4.7)

- **Ce a dispărut din magazin:** „Nu mai sunt de vânzare” arată jocurile din biblioteca ta pe care Steam nu le mai vinde, în trei grupuri: Nu se mai vinde, Pagina din magazin a dispărut, Nu în țara ta. Ție îți rămân și le poți juca în continuare.
- **De când:** Steam nu spune când a dispărut un joc. Așa că programul se uită singur o dată pe zi și notează ziua. Pentru tot ce dispăruse înainte de prima verificare, lista spune „înainte de” acea zi.
- **Fără alarmă falsă:** un joc contează abia când lipsește și la o a doua verificare, 12 ore mai târziu. Dacă magazinul susține că au dispărut deodată cele mai multe dintre jocurile tale, nu se notează nimic.
- **Mesaje doar dacă vrei:** când dispare un joc sau și când revine unul. Poate fi urmărită și lista ta de dorințe, pentru că ce dispare de acolo nu se mai poate cumpăra de la Steam. Ambele sunt oprite până le pornești tu.
- **Și pe Android și iPhone:** pagina „Nu mai sunt de vânzare” din bibliotecă arată aceeași listă. Telefonul nu păstrează nimic.
- O deschizi cu butonul „Nu mai sunt de vânzare” de pe pagina „Statistici”. Costă o întrebare către Steam la fiecare 200 de jocuri, fără cheie sau autentificare. Demourile, versiunile de test și instrumentele sunt lăsate deoparte dacă nu vrei să le vezi. Lista se poate salva ca tabel CSV.

## 🧩 Vezi ce DLC-uri le lipsesc jocurilor tale și cât costă (3.4.9)

- **Ce lipsește:** „DLC-urile jocurilor tale” arată DLC-urile jocurilor tale care nu sunt în contul tău, cu prețul de azi, reducerea și ziua în care se termină oferta. Poți comuta între: Toate cele lipsă, La ofertă, Gratuite, Noi, Jocuri.
- **Cât de complet este fiecare joc:** jocurile arată câte dintre DLC-urile lor ai și cât costă împreună cele lipsă, azi și fără reduceri.
- **Nu ghicește:** ce ai se află în lista de licențe Steam de pe acest PC. Dacă lista lipsește, pagina spune asta în loc să declare totul lipsă.
- **Mesaje doar dacă vrei:** când apare un DLC nou pentru unul dintre jocurile tale sau când unul este la reducere, de la o reducere și până la un preț alese de tine. Fiecare ofertă este anunțată o singură dată. Oprit până îl pornești tu.
- **Și pe Android și iPhone:** pagina „DLC-urile jocurilor tale” din bibliotecă arată aceleași liste. Telefonul nu păstrează nimic.
- O deschizi cu butonul „DLC-urile jocurilor tale” de pe pagina „Statistici”. Costă o întrebare către Steam la fiecare 200 de jocuri și la fiecare 200 de DLC-uri, fără cheie sau autentificare. Programul nu cumpără niciodată nimic: un dublu clic doar deschide pagina din magazin. Listele se pot salva ca tabel CSV.

## 🚀 Vezi, schimbă și recuperează opțiunile de lansare ale tuturor jocurilor tale (3.5.0)

- **Toate într-o listă:** Steam ascunde opțiuni de lansare precum `-novid` în proprietățile fiecărui joc. „Opțiuni de lansare” le arată pentru toată biblioteca ta, cu căutare și ca tabel CSV.
- **Schimbate doar cât timp Steam este închis:** Steam își scrie singur fișierul la ieșire și ar anula orice modificare. Așa că o modificare așteaptă și este scrisă imediat ce Steam este închis. Programul nu închide niciodată Steam pentru asta și face întâi o copie a fișierului.
- **Nu se mai pierde nimic:** opțiunile de lansare nu sunt în Steam Cloud. Dacă dispar de pe acest PC, de exemplu după o nouă instalare Steam, „Adu înapoi ce s-a pierdut” le pune la loc. Programul notează fiecare modificare cu ziua ei.
- **Multe jocuri deodată:** alege mai multe jocuri ca să adaugi ceva, să scoți ceva sau să folosești un șablon al tău. Ce pare o scăpare este marcat: ghilimele deschise, un cuvânt de două ori, un `%command%` lipsă.
- **Pe Android și iPhone, doar de citit:** o opțiune de lansare poate porni orice program, așa că niciun telefon nu poate schimba una. Parolele și cheile din ele sunt acoperite înainte ca PC-ul să le trimită.
- O deschizi cu butonul „Opțiuni de lansare” de pe pagina „Statistici”. Steam nu este întrebat nimic, totul se întâmplă într-un fișier de pe acest PC.

## 👥 Câți oameni joacă jocurile tale chiar acum (3.5.2)

- **O privire în fiecare lobby:** „Număr de jucători” arată pentru toată biblioteca ta câți oameni au pornit fiecare joc în acest moment, cu căutare, filtru și ca tabel CSV.
- **De la înghesuială la pustiu:** fiecare joc spune cât de viu este. Jocurile fără niciun suflet sunt marcate, la fel și cele în care PC-ul tău în idle este toată comunitatea. Dacă Steam nu numără un joc, scrie asta în loc să arate un zero.
- **Ce este obișnuit:** Steam spune mereu doar numărul de acum. De aceea programul notează cel mai bun număr al fiecărei zile și arată după trei zile dacă joacă mai mulți sau mai puțini oameni ca de obicei, precum și cel mai mare număr văzut.
- **Când un joc se trezește sau adoarme:** dacă vrei, primești un mesaj, pe PC, pe telefon sau pe Discord. Contează abia când o a doua verificare, câteva ore mai târziu, spune la fel, pentru că la patru dimineața orice joc este liniștit. Oprit până îl pornești tu.
- **Pe Android și iPhone:** aceeași listă cu căutare și filtru, și în demo. Jocurile ascunse rămân pe dinafară.
- O deschizi cu butonul „Număr de jucători” de pe pagina „Statistici”. Nu este nevoie nici de cheie, nici de autentificare. Steam răspunde pentru câte un joc pe întrebare, așa că o bibliotecă mare este întrebată în porții mici, împărțite pe zi; tu hotărăști cât de des și cât de repede.

## ☁️ Vezi salvările din Steam Cloud și copiază-le pe PC (3.5.3)

- **O privire în nori:** „Salvări în Steam Cloud” arată pentru ce jocuri păstrează Steam fișiere de-ale tale, câte și cât de mari, și pentru jocuri care nu sunt instalate. Cu căutare, filtru și ca tabel CSV, iar pentru fiecare joc lista fișierelor lui.
- **Copii acasă:** un buton pune copii într-un folder de pe PC-ul tău, fiecare joc în al lui. După aceea se aduc doar fișierele noi și cele schimbate. Dacă vrei, programul face asta singur; este oprit până îl pornești tu.
- **Versiunile mai vechi rămân:** când o salvare se schimbă, copiile tale anterioare sunt păstrate, implicit trei din fiecare fișier. Ce dispare din cloud rămâne pe PC-ul tău.
- **Doar citește:** în cloud nu se schimbă, nu se șterge și nu se încarcă nimic. Dacă unitatea se umple prea tare, copierea se oprește la timp și îți spune.
- **Pe Android și iPhone:** aceeași listă cu căutare și filtru, și în demo, și un buton care pune PC-ul să copieze un joc sau pe toate. Copiile ajung mereu pe PC, iar telefonul nu vede nume de fișiere.
- O deschizi cu butonul „Salvări în Steam Cloud” de pe pagina „Statistici”. Folosește autentificarea web pe care ai configurat-o deja pentru pachetele gratuite. O privire costă o întrebare către Steam; copierea mai costă una pentru fiecare joc cu ceva nou.

## 📌 Notițe, note și stări proprii pentru fiecare joc (3.5.5)

- **Unde rămăsesem?** „Notițe despre jocuri” păstrează câte o notiță pentru fiecare joc: unde te-ai oprit, ce urmează, ce ușă să nu mai deschizi niciodată. Cu căutare prin nume și texte, filtre, jocuri fixate sus și ca tabel CSV.
- **Nota ta, verdictul tău:** cinci stele cu jumătăți, 1–10 sau 1–100; poți schimba oricând scara și nu se pierde nimic. Tot acolo spui dacă un joc este terminat, pe pauză sau abandonat, iar „Mormanul rușinii” află imediat. O listă arată ce ai terminat, dar nu ai notat niciodată.
- **Un memento la momentul potrivit:** dacă vrei, notița apare când pornești un joc, iar la final ești întrebat unde te-ai oprit. Jocurile ținute în idle nu contează. Oprit până îl pornești tu.
- **Privat:** notițele rămân în folderul programului. Steam nu le vede niciodată, nu sunt scrise în jurnal, iar mesajele către telefon spun doar că există o notiță, nu și ce scrie în ea.
- **Pe Android și iPhone:** citește, scrie, dă note și fixează de pe canapea, și în demo. Dacă între timp notița a fost schimbată pe PC, nu se suprascrie nimic, ci ești anunțat. Telefonul nu păstrează nicio copie, iar tu hotărăști ce telefoane au voie să vadă notițele.
- O deschizi cu butonul „Notițe despre jocuri” de pe pagina „Statistici” sau cu „Notiță și notă” din meniul unui joc. Mementourile trebuie să știe ce joc rulează; unde Steam nu spune, notițele funcționează oricum.

## 🛍️ Jocurile tale din alte magazine, comparate cu Steam (3.5.6)

- **Ce am și unde?** „Jocuri din alte magazine” arată ce ai la Epic, GOG și Amazon, citit din Epic Games Launcher, GOG Galaxy, Heroic și Amazon Games. Dacă ai legat în GOG Galaxy conturi Xbox, Ubisoft sau altele, apar și jocurile lor. Cu căutare, filtre, orele tale și ca tabel CSV.
- **Nu cumpăra de două ori:** lista marchează ce ai și pe Steam și ce este pe lista ta de dorințe Steam, deși îl ai deja în altă parte.
- **Cinstit cu numele:** comparația se face după nume. Dacă diferă doar ediția, de exemplu „Ultimate Edition”, scrie „probabil”, iar remasterizările rămân jocuri separate. Dacă două jocuri au doar același nume, un clic dreapta încheie comparația.
- **Un mesaj, dacă vrei:** când ai un joc de două ori sau când ai deja în altă parte ceva de pe lista de dorințe. Oprit până îl pornești tu.
- **Pe Android și iPhone:** aceeași listă cu căutare și filtre, și în demo. Folderele nu se trimit niciodată, jocurile ascunse rămân pe dinafară, iar tu hotărăști ce telefoane au voie să o vadă.
- O deschizi cu butonul „Jocuri din alte magazine” de pe pagina „Statistici”. Se citesc doar fișierele pe care launcherele le țin pe acest PC: fără autentificare, fără internet și nimic nu se schimbă acolo. Un launcher care nu este instalat este pur și simplu sărit.

## 🤝 Programe care pornesc și se încheie odată cu jocurile tale (3.5.8)

- **Ajutoarele tale vin cu tine:** OBS, Discord, un manager de moduri sau propriul tău script pornesc singure când începi să joci și se închid când ai terminat. După joc există o scurtă așteptare, ca o blocare să nu închidă totul.
- **Pentru fiecare program, planul lui:** pentru toate jocurile, toate în afară de câteva sau doar anumite jocuri; odată cu jocul sau după el (bun pentru o copie de siguranță); cu întârziere, opțiuni de pornire, folder propriu și minimizat (Windows).
- **Închide politicos:** lasă deschis, roagă-l să se închidă sau închide forțat la nevoie. Un program care rula deja dinainte nu este închis niciodată.
- **Contează doar jocul adevărat:** jocurile ținute doar în idle nu pornesc nimic.
- **Pe Android și iPhone:** vezi ce programe sunt deschise și ce s-a întâmplat ultima dată, și în demo, și poți activa sau dezactiva fiecare. Un telefon nu poate nici adăuga, nici porni un program și nu vede niciodată un fișier sau un folder.
- O deschizi cu butonul „Programe pentru jocurile tale” de pe pagina „Statistici”; „Pornește cu acest joc” din meniul unui joc atribuie repede unul. Un program care cere drepturi de administrator nu este pornit; istoricul spune asta.

## 🧩 Urmărește și salvează modurile tale din Atelier (3.5.9)

- **Vezi ce fac modurile tale:** „Moduri din Atelier” arată fiecare mod din Atelierul Steam de pe acest PC: care are o actualizare, care a fost schimbat de când ai jucat ultima dată și care a dispărut din Atelier. Cu căutare, filtre, mărime și ca tabel CSV.
- **Păstrează ce s-ar pierde:** când un autor șterge un mod, Steam îl elimină mai devreme sau mai târziu și de pe PC-ul tău. La cerere, programul copiază întâi modurile într-un folder ales de tine: toate, doar cele ale anumitor jocuri sau doar cele care tocmai au dispărut.
- **Drumul înapoi după o actualizare proastă:** păstrează până la 20 de versiuni mai vechi ale fiecărui mod, pentru ziua în care o actualizare îți strică salvarea.
- **Fără alarmă falsă:** un mod dispărut este anunțat abia după o a doua verificare, iar dacă Steam susține că au dispărut deodată mai multe moduri, adică tot ce ai, programul nu crede. Mesajele despre moduri dispărute sau actualizări sunt oprite până le pornești tu.
- **Pe Android și iPhone:** aceeași listă cu căutare și filtre, și în demo. De acolo poți porni o verificare nouă sau o copiere; fișierele rămân mereu pe PC, iar folderele nu se trimit niciodată.
- O deschizi cu butonul „Moduri din Atelier” de pe pagina „Statistici”. Nu este nevoie de cheie sau autentificare. Programul copiază doar ce a descărcat deja Steam și nu schimbă nimic în folderele Steam.

## 📔 Un jurnal cu ce ai jucat cu adevărat (3.4.1)

- **Fără idle:** Steam adună joaca și idle-ul, așa că orele lui spun puțin aici. Jurnalul notează fiecare joc care rulează fără să îl fi pornit acest program, cu începutul și sfârșitul lui.
- **Orele tale reale, din prima zi:** lista „Orele reale ale bibliotecii” scade din orele Steam idle-ul știut de acest program, pentru fiecare joc și pentru toată biblioteca ta.
- **Patru liste și un grafic:** jocuri, zile, sesiuni și ore reale, pentru azi, 7 zile, 30 de zile, un an sau tot, alături de aceeași perioadă dinainte. Poți căuta în ele și le poți salva ca tabel CSV.
- **Regulile tale:** sesiunile prea scurte sau atât de lungi încât ai uitat să închizi jocul nu contează; pauzele scurte țin de sesiune; o noapte de joacă poate ține de seara dinainte; anumite jocuri rămân pe dinafară. Poți șterge sesiuni sau le poți lăsa uitate pe cele vechi.
- **Mesaje, dacă vrei:** un memento pentru pauză, un semn când ți-ai atins limita zilei și un rezumat în fiecare săptămână sau lună. Sunt oprite până le pornești tu.
- **Și pe Android și iPhone:** pagina „Jurnal de joc” din bibliotecă arată aceleași liste. Telefonul nu păstrează nimic din ele și nu poate șterge nimic.
- O deschizi cu butonul „Jurnal de joc” de pe pagina „Statistici”; opțiunile sunt la „Jurnal de joc” în setări. Sesiunile sunt notate pe Windows și Linux cât timp rulează programul. Pe Mac, Steam nu spune ce joc rulează, așa că acolo funcționează doar orele reale. Idle-ul dinainte ca programul să țină evidența nu este cunoscut și contează ca jucat.

## 👥 Compară cu prietenii (3.1.2)
Timpul tău de joc lângă cel al prietenilor tăi de pe Steam: toate orele, ultimele două săptămâni și fiecare joc pe care îl aveți în comun. Aplicația vede doar ce arată Steam tuturor; profilurile închise apar ca private. Ce citește rămâne pe acest PC.

- **Trei vederi:** „Prieteni” îi arată pe toți după ore, cu locul tău și cu cine este imediat în fața și în spatele tău. „Un prieten” te pune lângă o singură persoană, joc cu joc. „Joc cu joc” arată locul tău printre toți prietenii care au același joc.
- **Aceeași regulă pentru toți:** propriile tale ore sunt întrebate la fel ca ale prietenilor, așa că nimeni nu pornește cu avans. Cât timp rulează jocuri, orele tale cresc mai departe în listă.
- **Unde se găsește:** butonul „Compară cu prietenii” de pe pagina *Statistici*. Aplicația întreabă de câte un prieten pe rând, cel mult o dată pe zi dacă nu vrei mai repede. Pot fi lăsate deoparte anumite persoane și anumite jocuri.

## 🏅 Compară realizările (3.2.6)
Realizările tale lângă cele ale prietenilor tăi Steam: toate la un loc, prieten cu prieten și joc cu joc, până la fiecare realizare în parte. Aplicația vede doar ce arată Steam tuturor. Ce citește rămâne pe acest PC; în afară de el, doar telefoanele tale asociate o pot afișa.

- **Trei vederi:** „Prieteni” îi așază pe toți după realizări deblocate, jocuri la 100 % sau finalizare medie. „Un prieten” te pune lângă o singură persoană, joc cu joc, și poate arăta doar jocurile în care unul dintre voi are mai multe. „Joc cu joc” arată locul tău în fiecare joc și cine are cele mai multe.
- **Până la fiecare realizare în parte:** dublu clic pe un joc ca să vezi fiecare realizare, ce trebuie făcut pentru ea, cât de rară este în lume și de când o are fiecare dintre voi. Întâi vine ce are doar prietenul tău. Textele realizărilor ascunse rămân ascunse dacă nu vrei să le vezi.
- **Blând cu Steam:** o întrebare acoperă până la 100 de jocuri, iar mai târziu sunt întrebate din nou doar jocurile cu timp de joc nou, cel mult la trei zile dacă nu vrei mai repede. Pauza, numărul de prieteni și vechimea se pot regla.
- **Unde se găsește:** butonul „Compară realizările” de pe pagina *Statistici*. Prietenii și jocurile lăsate deoparte la comparația orelor sunt lăsate deoparte și aici.
- **Și pe Android și iPhone:** „Compară realizările” pe pagina de statistici a aplicației și pe pagina fiecărui joc: clasamentul, un prieten și fiecare realizare a unui joc cu data ei. Tu hotărăști pe PC ce telefoane au voie să le vadă (`remote_friend_achievements`): ca la ore, toate, cele cu „Control”, doar telefoanele de administrator sau niciunul. Totul călătorește criptat, iar telefonul nu păstrează nimic.

## 🎲 O seară de jocuri cu prietenii de pe Steam (3.6.7)

- **Ce putem juca toți în seara asta?** Bifează cine participă, iar „Seară de jocuri” arată jocurile multiplayer ale întregului grup: cine le are, câte ore aveți împreună, recenziile și prețul. Salvează grupul și data viitoare ajunge un clic.
- **Nu doar ce au toți:** jocurile cu Remote Play Together au nevoie de un singur exemplar pentru toți. Apar și jocurile gratuite și cele care îi lipsesc doar unuia dintre voi, cu numele lui și prețul. Programul nu cumpără niciodată nimic.
- **Croit pe seara voastră:** online, cooperativ, unii contra altora, pe aceeași canapea sau în rețeaua locală; nou pentru toți sau cunoscut tuturor; după ore, recenzii, nume sau preț. Dacă tot nu vă înțelegeți, hotărăște tragerea la sorți, iar lista merge ca text în chatul vostru.
- **Nimeni nu este ghicit:** cine își ascunde jocurile pe Steam este numit, dar nu numărat. Magazinul este întrebat despre jocuri, niciodată despre oameni. Steam nu spune câți oameni încap într-un joc, așa că uitați-vă pe pagina din magazin înainte să îl instalați cu toții.
- **Pe Android și iPhone:** aceleași grupuri, filtre și tragere la sorți, și în demo. Tu hotărăști pe PC ce telefoane au voie să le vadă (`remote_night`): ca la ore, toate, cele cu „Control”, doar telefoanele de administrator sau niciunul. Numele călătoresc criptat, iar telefonul nu păstrează nimic.
- O deschizi cu butonul „Seară de jocuri” de pe pagina „Statistici”. Folosește cheia ta gratuită Steam Web API. Oamenii și jocurile lăsate deoparte la comparația cu prietenii rămân și aici pe dinafară.

## 🔎 Căutare în magazin (1.4.9)
Filă principală proprie după **📊 Statistici**: caută offline în tot catalogul Steam din cache (~200.000 de aplicații). Filtrează după tip, preț, reducere, realizări, scorul recenziilor, data lansării, platforme, Steam Deck, etichete, categorii, dezvoltator și editor – sau scrie un rând de căutare ca `trophies>=5000 price<=2`. **Ascunde jocurile pe care le ai** este pornit implicit. Căutări gata făcute: *peste 5.000 de realizări*, *cele mai ieftine jocuri pentru numărul de jocuri* (jocuri plătite adevărate, fără free-to-play, sortate după preț), *bine cotate și ieftine* și altele; salvează-le și pe ale tale. Coloanele, sortarea și limita rezultatelor sunt în *Opțiuni de afișare*; exportă ca CSV. Prima dată catalogul aduce o singură dată câmpurile suplimentare (aproximativ 25 de minute în fundal).

**În căutarea din magazin (1.9.0):** două coloane noi, *Timp de parcurgere* și *ProtonDB* (cât de bine merge un joc pe Linux și pe Steam Deck). Ambele pot fi sortate, filtrate în formular și scrise în rândul de căutare, de exemplu `deck:verified beat<=10` sau `proton:gold`. Butonul *Încarcă timpii de parcurgere și ProtonDB* întreabă pentru jocurile din căutarea actuală.

- **Pachete lângă Jocuri în căutarea din magazin:** fiecare bundle și pachet de pe Steam (aproximativ 49.500) cu numărul lui de jocuri, câte dintre ele sunt noi pentru tine și prețul pe joc nou. Cu căutări gata făcute ca *Cele mai ieftine pe joc* sau *Totul până la 1 €*, filtre și sortare. Prima încărcare durează aproximativ zece minute, apoi lista este acolo imediat. (2.1.1)
- **Marchează și adună:** bifează jocuri și pachete în ambele liste, de exemplu toate cele de 49 de cenți, iar *Pune în coș* le pune împreună în coșul tău Steam. Înainte vezi lista cu prețurile de azi. Ce ai deja, ce este deja în coș sau într-un pachet marcat este lăsat deoparte.
- **Programul nu plătește niciodată:** doar umple coșul. Cumpărarea o închei tu însuți pe pagina Steam.
- **Notă sinceră:** încărcarea pachetelor și a prețurilor a fost testată cu Steam-ul adevărat. Umplerea coșului unui cont conectat a fost testată până acum doar cu un Steam simulat.

- **Catalog de pachete:** opțiunile cache-ului au un bloc nou sub catalogul Steam. *Pune în cache tot catalogul de pachete* întreabă Steam despre fiecare număr de pachet care există și păstrează răspunsurile în `steam_cache.db`: nume, preț, conținut și reducere pentru tot ce este în magazin, plus ce dezvăluie Steam despre pachetele din afara lui. Despre multe dintre acestea Steam spune doar că există. (2.1.9)
- **În ritmul tău:** îl pornești, îl pui pe pauză și îl actualizezi separat de tot restul. Prima trecere durează aproximativ cinci până la șase ore; după o pauză sau o repornire continuă din același loc. Este oprit până îl pornești tu, iar tu alegi cât se încarcă.
- **Rămâne proaspăt de la sine:** pachetele pomenite în lista de modificări Steam sunt întrebate din nou în câteva minute. Pe lângă asta există treceri scurte după regula din tabelul de cache și una completă la fiecare 30 de zile. Actualizarea nu șterge niciodată nimic.
- **Căutarea de pachete inclusă:** cât timp catalogul este pornit, căutarea de pachete îi folosește lista și nu o mai încarcă pe a ei.

## 🔎 Căutare în fiecare coloană (0.5.9)
Fiecare tabel are câte o casetă de căutare pe coloană: text, `!word` (fără), `>20`, `<5`, `5..10`, `a | b` (sau).

## Noutăți pe Discord, Telegram și în alte locuri (2.6.0)

Totul este oprit până îl pornești și folosești conturile tale; nu există niciun serviciu comun la mijloc. Discord și Telegram pot citi ce se trimite acolo. Adresele și tokenurile sunt stocate criptat și nu apar niciodată în jurnal.

- **Încă patru locuri pentru noutăți:** Discord, Telegram, Home Assistant și orice webhook al tău (n8n, Node-RED, Slack …). Jocurile terminate, opririle, pachetele gratuite, evenimentele Steam, căderile de internet și raportul de dimineață ajung acolo, și fără telefon.
- **Fiecare folosește propriul acces:** nu există niciun serviciu comun la mijloc, iar totul este oprit până îl pornești tu. Adresele și tokenurile sunt păstrate criptat și înnegrite în jurnal.
- **Fiecare loc are regulile lui:** care mesaje, cu sau fără numele jocurilor, silențios sau nu. Orele de liniște, gruparea și o limită zilnică se aplică tuturor. Home Assistant și propria ta adresă pot primi și un semn de viață regulat.
- **Testează înainte să te bazezi pe el:** fiecare loc are un buton de test și spune în cuvinte simple ce nu merge. Discuția Telegram este găsită la apăsarea unui buton. Dacă un serviciu se blochează, celelalte și jocurile merg mai departe.

### Discord

1. În Discord: clic dreapta pe canalul tău → Edit Channel → Integrations → Webhooks → New Webhook.
2. Copiază URL-ul webhook și lipește-l mai sus.
3. Trimite un mesaj de probă, apoi pornește-l.

### Telegram

1. În Telegram scrie-i /newbot lui @BotFather, alege un nume și lipește mai sus tokenul.
2. Deschide-ți botul nou, atinge Start și scrie-i orice.
3. Apasă „Găsește-mi chatul”, trimite un mesaj de probă, apoi pornește-l.

### Home Assistant

1. În Home Assistant deschide-ți profilul → Security → creează un token de acces cu viață lungă și lipește-l mai sus. Calea „webhook” nu are nevoie de token, doar de ID-ul declanșatorului webhook.
2. Trimite un mesaj de probă, apoi pornește-l.
Ca eveniment (steam_idle_message) sau webhook, automatizările tale pot reacționa la fel, titlu și text.

### Adresa ta proprie (webhook)

Pentru tot ce mai acceptă un webhook, de exemplu n8n, Node-RED, Slack, Mattermost sau un script propriu. În afara rețelei de acasă adresa trebuie să înceapă cu https.

## 🌐 O extensie de browser care arată pe paginile Steam cât de departe este aici un joc (2.7.8)

- **O casetă pe pagina jocului:** în magazin, în comunitate și la cartonașele de schimb vezi orele, ținta, realizările și dacă jocul rulează. Un clic îl pornește sau îl oprește. Dacă este pe lista ta de gratuite, caseta o spune.
- **Semne mici pe imagini:** în căutare, în liste și pe pagina de start, fiecare joc din biblioteca ta își poartă orele. ▶ = rulează, ✓ = țintă atinsă.
- **Preț și cel mai mic preț (3.2.3):** pe pagina din magazin a unui joc pe care încă nu îl ai, caseta arată prețul de azi, cel mai mic preț din toate timpurile cu ziua lui și cât de departe sunt unul de altul. La cel mai mic preț se face verde. Este nevoie de propria ta cheie gratuită IsThereAnyDeal în setările de preț ale programului.
- **Fără cheie:** caseta arată cel mai mic preț pe care l-a văzut chiar programul și de când urmărește. Nu susține că acesta a fost cel mai mic din toate timpurile.
- **Reglabil:** oprește-o în program sau în extensie, arat-o și pentru jocurile pe care le ai și alege cât de aproape de cel mai mic preț se face caseta verde.
- **Cât valorează lucrurile (3.6.4):** în căutarea din piață și în inventarul tău, un semn mic pe fiecare obiect arată cât ai primi pe el după taxe și câte ai. Valorile vin din ce știe deja programul, așa că o pagină plină nu costă nicio întrebare către Steam. „≈” marchează o valoare aproximativă din lista întregii piețe.
- **Obiectul a cărui pagină este deschisă:** prețul, cât primești după taxe, câte ai, schimbarea pe 30 de zile și pe un an, intervalul din ultimul an și vânzările din ultimele 24 de ore.
- **Inventarul tău:** pagina inventarului arată câte obiecte ai și cât aduc după taxe.
- **Insigne:** pe pagina unei insigne, un clic află cât costă cartonașele lipsă pentru nivelul următor și pentru cel mai înalt. Butonul următor deschide pagina de cumpărare Steam cu acele cartonașe.
- **Doar privește:** extensia nu cumpără, nu vinde și nu confirmă niciodată nimic, asta faci tu pe Steam. Fiecare parte poate fi oprită, iar tu alegi ce sumă arată semnele și de la ce sumă încolo apar.
- **Pictograma din browser:** arată câte jocuri rulează. Dă clic pe ea ca să le vezi, să oprești unele anume și să pornești sau să oprești timpul de joc.
- **Cum o obții:** Setări → Extensie de browser → „Configurează extensia” arată cei trei pași. Merge în Chrome, Edge, Brave, Opera, Vivaldi și Firefox. Extensia nu este încă în magazinele browserelor, așa că o încarci dintr-un folder; după o actualizare a programului se reînnoiește singură. Firefox o uită când se închide.
- **Privată:** vorbește doar cu programul de pe același PC, cu propria ei cheie. Nu vede nici parole, nici conectarea ta la Steam și nu poate debloca realizări. Dacă vrei, are voie doar să privească.

## 🔤 Alege-ți fontul: 60 incluse, peste 1.800 în plus la cerere (3.6.1)

- **Fiecare parte cu fontul ei:** la „Stil” → „Fonturi” alegi cu ce sunt scrise textul, titlurile, listele și codul. Fereastra se schimbă imediat, iar un clic aduce înapoi fontul obișnuit.
- **O listă care se descurcă cu mii:** fiecare nume este scris cu propriul font, chiar înainte să îl încarci. Caută și filtrează după fel, origine și scriere și încearcă propria ta propoziție la orice mărime.
- **Încarcă doar ce îți place:** 60 de familii vin cu programul. Peste 1.800 gratuite de la Google Fonts pot fi încărcate una câte una cu „Încarcă”, mereu verificate și cu licența lor.
- **Colecția ta:** cu „Foldere proprii” îi arăți programului folderele tale de fonturi. Sunt doar citite, nimic din ele nu este schimbat sau copiat.
- **Fără căsuțe goale:** ce nu poate scrie un font, cum ar fi araba, hindi sau japoneza, este scris de altul potrivit. Pentru 19 scrieri vin și mici fonturi Noto, în caz că sistemul tău nu are niciunul.

## 🎲 Zarul fonturilor: alt font la fiecare câteva minute, ore, zile, săptămâni sau luni (3.6.6)

- **O surpriză după program:** cu „Schimbă fontul la întâmplare” de la „Fonturi”, fereastra trage la sorți un font nou la fiecare 20 de minute, la fiecare 3 zile sau o dată pe lună, cum vrei. Este oprit până îl pornești tu.
- **Regulile tale:** alege ce fonturi participă (incluse, favorite, cele de pe acest PC sau toate), ce feluri și dacă se schimbă totul, doar titlurile sau fiecare parte separat. Niciun font nu vine de două ori înainte să le fi venit rândul tuturor.
- **Mereu o cale înapoi:** „Adu înapoi fontul meu” din notă, din meniul pictogramei sau Ctrl+Shift+F îți aduce imediat propriul font. Aceste butoane sunt scrise mereu cu fontul obișnuit, chiar dacă zarul a nimerit hieroglife.
- **Nu stă în cale:** participă doar fonturile care pot scrie limba ta, nu se încarcă nimic de pe internet, iar o schimbare așteaptă cât timp scrii, derulezi sau răspunzi la o întrebare. Idle-ul nu observă nimic din toate astea.
- **Încearcă fonturile cu textul tău:** la „Fonturi”, textul tău de probă poate fi arătat în fiecare rând al listei („Și în listă”), cu mostre gata făcute pentru litere și semne care se confundă, precum 0 și O. Marchează-le pe cele mai bune cu o stea.
- **Pagini proprii:** setările se încheie acum cu „Fonturi” și, sub ele, „Limbi”. Limbile se descarcă și se înlătură chiar acolo, fără altă fereastră, iar dialectele vor primi o listă a lor.
