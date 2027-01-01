# Realizări 🏆

> Realizările sunt **oprite implicit**. Deblocarea lor este hotărârea ta – mulți jucători o socotesc trișare în propriul profil, iar unele jocuri reacționează la ea.

## Moduri

- **Doar realizări:** programul trece prin jocurile cu realizări și le deblochează, fără idle de timp de joc (sesiune de 5 secunde pe joc).
- **Vedere a realizărilor pe joc** (0.6.7): clic dreapta pe un joc › *Realizări …* arată fiecare realizare cu rata ei de deblocare. Deblochează sau **blochează la loc** realizări separate.
- **Deblocare naturală** (0.6.8): întâi realizările cele mai răspândite (după rata mondială), cu o pauză la întâmplare între ele – arată ca un joc adevărat, nu ca 50 de trofee într-o secundă.

## Setări

| Setare | Înțeles |
|---|---|
| Jocuri simultane (`achievements_max_parallel`) | separat de timpul de joc, implicit 1 |
| Maximum pe joc (`achievements_max`) | `0` = toate |
| Pauză între ele (`achievements_delay_seconds`) | secunde între două realizări |
| La întâmplare până la (`achievements_delay_max_seconds`) | la deblocarea naturală: pauză la întâmplare între cele două valori |
| Ordine naturală (`achievements_natural`) | întâi cele răspândite |
| Ordine (`achievements_order`) | progres, cele mai multe/puține realizări, cele mai multe rămase, nume, aleatoriu |

## Ritm de deblocare ca o parcurgere (1.5.4)

Pentru modul Realizări: ordinea și pauzele urmează o parcurgere reală în loc de un număr fix de secunde. Fiecare joc rămâne deschis tot timpul lui și își păstrează locul. Gândit pentru realizări single-player pe contul tău; lista de excluderi (jocuri multiplayer și cu antitrișare) rămâne valabilă.

- **Ordine și pauze după ratele mondiale de deblocare:** întâi realizările obișnuite, și cu cât următoarea este mai rară, cu atât pauza este mai lungă. Tu setezi orele pe joc sau minutele medii pe realizare.
- **Sau ca profilul public al unui prieten:** aceeași ordine și aceleași pauze ca în timpii de deblocare ai prietenului, mai repede dacă vrei. Realizările pe care prietenul nu le are și jocurile pe care profilul nu le arată urmează ratele mondiale sau rămân blocate – alegerea ta.
- **Implicit oprit, fiecare valoare reglabilă:** grup nou de setări *Ritm de deblocare (ca o parcurgere)*, cu abatere aleatorie, cea mai scurtă și cea mai lungă pauză și o previzualizare live (`ach_pace_*` în `config.json`). Lista de excluderi se aplică în continuare, o rulare oprită continuă mai târziu, iar Steam arată ca întotdeauna data reală a deblocării.

## Ritm de deblocare după profiluri reale (2.5.4)

- **Mai multe profiluri:** Până la cinci profiluri publice pot servi drept șablon. Aplicația îl ia pe primul care se potrivește sau pe cel cu cele mai multe realizări. Trece peste profilurile care sunt private, au prea puține ore de deblocare sau au primit cele mai multe realizări în aceeași clipă.
- **Se potrivește cu timpul tău:** Ia ordinea și pauzele sau doar ordinea și întinde sau strânge tot șablonul la orele pe care le vrei. Realizările care îi lipsesc profilului pot fi puse între ele, acolo unde se potrivește rata lor mondială. La cerere, noaptea nu se deblochează nimic.
- **Previzualizare pe joc:** „Șablon de ritm” de la realizările unui joc arată ordinea, pauza și ora așteptată înainte să se întâmple ceva. Fiecare joc poate avea propriul profil.
- **Se păstrează puțin:** Doar numele realizărilor și secundele dintre ele, niciun nume, niciun SteamID, nicio dată. Un joc pus pe pauză continuă cu același șablon, chiar și offline (30 de zile, reglabil, se poate șterge pe pagina cache-ului).

## 100 % pierdut: jocuri terminate care au primit realizări noi (3.2.0)

Un dezvoltator adaugă realizări la un joc pe care l-ai terminat demult, iar jocul cade pe tăcute sub 100 %. Programul ține minte jocurile tale perfecte, le compară cu Steam și îți spune când se întâmplă. Cu o cheie Web API este întrebat Steam însuși; fără ea se citesc doar fișierele clientului Steam de pe acest PC, așa că unele schimbări apar târziu.

- **Programul îți păzește jocurile perfecte:** când un dezvoltator adaugă realizări la un joc pe care l-ai terminat de mult sau resetează câteva, jocul scade pe tăcute sub 100 %. Acum primești un mesaj, iar o listă arată ce joc a fost, când s-a întâmplat și câte realizări lipsesc.
- **Înapoi la 100 %:** tu alegi dacă modul Realizări ia imediat astfel de jocuri, așteaptă câteva zile sau ți le lasă ție. Un buton din listă predă un joc sau pe toate, după o întrebare.
- **Reparat:** modul Realizări nu se mai uita niciodată la un joc terminat o dată, așa că realizările apărute mai târziu rămâneau blocate pentru totdeauna.
- **Totul reglabil:** cât de des se uită, ce se anunță și de la câte realizări noi, jocurile din familia Steam, mesajele pe PC și pe telefon.
- **Android și iPhone:** aceeași listă cu aceleași butoane, pe pagina Realizări și pe prima pagină imediat ce este vreun joc rămas.

## Cel mai rapid 100 %, căutare de ghiduri și realizări în timp (1.6.5)

- **Ce joc este aproape gata?** *Cel mai rapid 100 % …* din prezentarea generală și din statistici îți ordonează jocurile neterminate după cât le mai stă în cale, pe baza ratelor mondiale de deblocare ale realizărilor care îți mai lipsesc. Efortul este un număr de puncte pentru compararea jocurilor, nu un număr de ore.
- **Un ghid pentru fiecare realizare:** *Caută un ghid* deschide o căutare exact pentru această realizare, pe Steam, Google, DuckDuckGo, Bing, YouTube sau la o adresă a ta.
- **Realizări în timp:** un grafic cu bare din statistici îți arată deblocările pe zi, săptămână, lună sau an, cu cea mai bună zi și zilele la rând. Cu o cheie API timpii vin de la Steam, fără ea din fișierele clientului Steam de pe acest PC. Fiecare opțiune este în setări (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Liste

File **Toate / Rămase / Terminate / Verificate / Sărite**. *Verificate* sunt jocurile la care nu s-a putut debloca nimic (de exemplu realizări protejate de server).

- **Reîncearcă cele protejate:** filele de la Realizări au un buton nou *🔁 Reîncearcă cele protejate (n)*, ca *Reîncearcă cele sărite* de la Pachete gratuite. Trimite fiecare titlu din *Verificate* înapoi la *Rămase*, iar următoarea rulare de realizări îl verifică din nou după lista actuală Steam. Realizările pe care Steam le marchează ca protejate (doar de pe server) tot nu pot fi deblocate de nicio unealtă – o reîncercare ajută când un joc a fost actualizat sau ceva a eșuat înainte. (0.9.4) Din 0.9.6 butonul *🔁 Încearcă din nou ▾* apare doar în fila *Verificate*, pus deoparte și fără număr; meniul lui oferă toate titlurile protejate, iar un singur titlu este reîncercat cu clic dreapta.
- **Fără licență:** după un weekend gratuit, o rambursare sau un împrumut jocul rămâne în listă, dar Steam nu îl mai pornește. Asemenea jocuri sunt socotite verificate, în loc să eșueze la fiecare rulare, și revin singure după ce le ai. (1.7.5)
- **Rularea merge mai departe:** Steam nu deblochează realizările unui DLC care nu este pe contul tău, iar programul bătea totuși la ușa fiecăreia. Acum întreabă întâi Steam, le lasă deoparte, bifează jocul după ce tot restul este gata și îi dă locul următorului. Sunt lăsate deoparte și realizările arhivate de dezvoltator. (2.4.5)
- **„DLC-uri lipsă”:** Un buton deasupra listei de realizări arată fiecare asemenea DLC cu jocul lui, numărul de realizări și prețul. Unul gratuit se deschide în Steam cu un clic; programul nu cumpără și nu adaugă niciodată nimic singur. (2.4.5)
- **Revine singur:** După ce DLC-ul este pe cont, la 10 minute după ce l-ai deschis în Steam sau după 7 zile, jocul este din nou în lucru. Toate acestea pot fi reglate sau oprite. (2.4.5)
- **Fără pauză după un refuz:** Dacă Steam respinge o realizare, programul nu mai așteaptă înaintea următoarei. (2.4.5)
- **Numere de rând:** numărul din extrema stângă arată locul în listă, așa cum este ea arătată chiar acum. Este doar un reper la derulare și nu sortează nimic; ordinea vine din meniu. Se poate opri în setări. (1.7.6)

## Realizări protejate

Unele jocuri își țin realizările pe serverele lor. Programul citește schema Steam (`appcache/stats/UserGameStatsSchema_<id>.bin`) și sare peste ele în loc să încerce iar și iar. Jocurile pe care Steam le refuză (de exemplu cu o eroare de inițializare) sunt sărite pentru rularea curentă.

## Numere dinainte

Cu o cheie API vezi imediat *deblocate / total* pentru fiecare joc, iar jocurile la 100 % sunt sărite automat. Fără cheie, doar jocurile pe care Steam le are deja în cache arată numere.

**Două numere de realizări** (1.0.9): *Toată biblioteca* numără fiecare realizare din fiecare joc pe care îl ai. *Ca profilul Steam* lasă deoparte jocurile marcate în magazin cu „Steam încă adună informații despre acest joc” – Steam nu le pune la socoteală în vitrina de realizări a profilului și la jocurile complete. Pornește sau oprește fiecare număr în Setări, lângă deblocarea naturală. Prima verificare citește o pagină din magazin la fiecare 2 secunde și apoi este ținută minte (`profile_features_cache.json`). Jocurile care nu mai au pagină în magazin nu pot fi verificate și sunt numărate. Din 1.1.3 setările arată cât de departe a ajuns verificarea (*x din y jocuri verificate*), iar *Reia verificarea …* șterge complet cache-ul și verifică din nou fiecare joc. Din 1.1.3 se citește pagina din magazin a fiecărui joc; „peste 100 de realizări” sau cartonașele de schimb nu dovedesc că un joc contează.

**Tot catalogul Steam** (1.1.9): cu *Pune în cache tot catalogul Steam* pornit, aplicația verifică nu doar biblioteca ta, ci fiecare aplicație de pe Steam – întâi jocurile tale, apoi restul. Jocurile noi sunt atunci deja cunoscute când sosesc. *Actualizează catalogul* întreabă doar despre aplicațiile noi și schimbate (și singur o dată pe zi), *Refă catalogul …* șterge `steam_catalog.json` și `profile_features_cache.json` și începe de la zero. Prima rulare completă durează aproximativ două zile în fundal. Are nevoie de cheia ta Web API și de SteamID64.

**Totul în catalog** (1.2.0): catalogul ține și detaliile din magazin ale fiecărei aplicații – felul (joc, demo, DLC, mod, software, coloană sonoră …), prețul, reducerea și dacă are realizări sau cartonașe de schimb. Numerele de realizări și verificarea profilului Steam sunt cerute doar pentru aplicațiile cu realizări. *Statistica catalogului …* arată totalurile.

**Verificarea profilului Steam acoperă din nou tot catalogul (întâi numerele, 429 încetinește)** (1.2.8): jocurile pe care magazinul le marchează cu *Steam Achievements* sunt verificate chiar dacă numărul lor exact este încă necunoscut, iar verificarea cuprinde tot catalogul de îndată ce numerele sunt acolo, în loc să aștepte detaliile din magazin.

**Potențialul realizărilor** (1.2.0): fila Realizări arată acum și câte realizări ai putea avea dacă ai revendica fiecare pachet gratuit și ai debloca fiecare realizare din el (*Potențial …*: realizările tale, pachetele gratuite pe care încă nu le ai, realizările lor, totalul, ce a mai rămas și pachetele gratuite cu cele mai multe realizări). Aplicațiile pe care le ai deja sunt numărate o singură dată.

**Tabel: ce este posibil pe tot Steamul** (2.2.1): **Totul dintr-o privire:** un tabel mic din fila Realizări are trei rânduri: *Bibliotecă*, *Cu toate pachetele gratuite* și *Toate jocurile de pe Steam*. Fiecare arată jocurile, realizările lor, ce ai deja și, la *Steam numără*, partea care apare pe profilul tău. Fiecare rând îl conține pe cel de deasupra. **Fără numere inventate:** ultimul rând are nevoie de catalogul Steam din cache; până atunci o spune, în loc să arate un zero. Cât timp mai sunt jocuri neverificate, *≥* înseamnă „cel puțin”. Jocurile care nu se mai vând sunt lăsate deoparte, iar o notă spune câte realizări înseamnă asta. **Reglabil:** butonul *Tabel* îl pliază, iar coloanele, jocurile care nu se mai vând și demo-urile pot fi comutate în setări. Într-o fereastră joasă lista vine întâi, iar un clic pe buton arată totuși tabelul.

## Editor de statistici și realizări (1.3.7)

Clic dreapta pe un joc → *Editează statisticile (schimbă valorile) …* deschide fiecare statistică a jocului: nume, valoare actuală, valoare implicită și limitele puse de joc. Atinge un rând, scrie o valoare nouă (merg și `1 000`, și `1,5`, și `1.5`) și apasă *Salvează*. Înainte să plece ceva spre Steam, programul verifică regulile jocului: este blocată o valoare sub minim, peste maxim sau mai mică decât înainte la o statistică ce poate doar să crească; un salt mai mare decât permite jocul pe salvare sau o schimbare foarte mare dă un avertisment. 🔒 marchează statisticile protejate (doar serverul jocului are voie să le schimbe), ⌀ valorile medii (doar de citit).

Înainte de fiecare salvare, valorile vechi ajung în `stats_backups/<AppID>/` din folderul de date; *Copie de siguranță …* le pune la loc. *Resetează tot …* (pornește-l întâi în setări) resetează fiecare statistică și, la alegere, și fiecare realizare – Steam nu poate anula asta. Toate opțiunile sunt în *Setări → Editor de statistici și realizări*; vezi [referința setărilor](ro-Settings-Reference).

## Seturi de realizări cu obiective (2.5.9)

- **Fila „Seturi”:** Clic dreapta pe un joc → realizări → „Seturi”. Fiecare actualizare, DLC sau clasă pe care Steam o listează ca set primește un rând propriu, cu o bară, ce a mai rămas și ce nu este la îndemână.
- **Un obiectiv pe set:** 50%, un număr simplu sau 0 ca să lași un set în pace. „Deblochează până la obiectiv” deblochează exact atât, implicit întâi pe cele mai obișnuite.
- **Rularea se ține de el:** După ce fiecare set și-a atins obiectivul, jocul este bifat, iar locul lui trece la următorul. Un obiectiv nou îl redeschide.
- **Și manual:** Realizările unui DLC lipsă și cele arhivate sunt marcate cu 🧩 și lăsate deoparte când deblochezi tu însuți, cum făcea deja rularea.
- **Un rezultat sincer:** Programul se uită din nou după salvare și spune câte a omis, a refuzat sau a luat înapoi Steam.
