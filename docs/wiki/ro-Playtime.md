# Timp de joc ⏱

## Timpul de joc se construiește din blocuri, pe propria pagină (3.1.7)

Un plan este făcut din blocuri care rulează unul după altul. Fiecare bloc spune ce jocuri, cât timp și în ce ordine.

- **Ce jocuri?** Toate jocurile / Jocuri plătite / Jocuri gratuite
- **Cât timp?** Fix: până când fiecare joc are … ore / Aleatoriu: fiecare joc primește orele lui, de la … la … / Fiecare joc … ore, oricâte are deja / Până când prețul pe oră este destul de mic / Preț pe oră, jocurile fără preț fix / Cât durează să termini jocul / Doar câteva minute, ca niciunul să nu rămână „niciodată jucat” / Până îl opresc eu
- **Și apoi?** Blocul următor abia după ce sunt gata toate / Blocul următor folosește imediat locurile libere

- **Blocuri în locul unei liste lungi de setări:** ce rulează, cât timp și în ce ordine se stabilește acum chiar pe pagina Timp de joc. Un plan este făcut din blocuri care rulează unul după altul, de exemplu: întâi jocurile plătite până la 36 până la 384 de ore, apoi fiecare joc gratuit până la 10 ore. Poți păstra mai multe planuri și comuta între ele.
- **Ore aleatorii care arată real:** fiecare joc primește ținta lui între două numere alese de tine, de la 1 minut la 1 milion de ore. O aruncă la zaruri o mică rețea neuronală care a învățat din timpi de joc reali: cele mai multe jocuri rămân aproape de capătul de jos, câteva devin preferate. Cunoaște și timpul de joc obișnuit pentru 4.623 de jocuri. Totul este în program, nu se întreabă nimic pe internet.
- **Ordine nouă:** întâi cel mai mare progres, socotit în procente din țintă.
- **Setările tale se mută singure:** prima pornire le transformă într-un plan care face același lucru ca înainte. Fișierul vechi rămâne alături, ca `config.before-plans.json`. Fiecare cont Steam are zarurile lui.
- **Android și iPhone:** aceleași blocuri se deschid de pe pagina Timp de joc a aplicației.

## Ascunde jocuri individuale în fiecare listă (3.2.2)

- **Să nu le mai vezi:** clic dreapta pe un joc și alege „Ascunde jocul”. Dispare din liste, iar câteva secunde un clic îl aduce înapoi. Un rând sub listă spune câte jocuri sunt ascunse și deschide o pagină unde ascunzi sau arăți multe deodată.
- **Merge mai departe:** un joc ascuns rămâne în idle și contează în continuare la totaluri. Asta este diferența față de lista de excluderi, care oprește un joc, dar îl arată în continuare.
- **Alegerea ta:** ascunde doar în unele locuri (timp de joc și realizări; statistici, rapoarte și instrumente; salvări, capturi de ecran și Atelier; telefon, voce și AI), arată un joc ascuns cât timp rulează, lasă jocurile ascunse complet în pace sau scoate-le din totaluri. Fiecare cont Steam are propriile jocuri ascunse.
- **Android și iPhone:** atinge un joc, apoi „Ascunde jocul”. Pagina *Liste* arată câte sunt ascunse și aduce înapoi unul sau pe toate.

## Cum funcționează

Pentru fiecare joc programul pornește un mic proces ajutător invizibil. Acesta îi spune lui Steam „eu sunt jocul 12345” prin propria bibliotecă a lui Steam – Steam arată jocul ca *pornit* și numără timpul de joc. Jocul adevărat nu este pornit niciodată, nu se descarcă nimic, jocul nici nu trebuie să fie instalat.

Ca o haină pe un scaun la cafenea: locul trece drept ocupat, deși nu mănâncă nimeni.

## Ce jocuri rulează?

Coada cuprinde toată biblioteca ta – jocuri cumpărate, licențe gratuite, aplicații/unelte instalate și AppID-uri adăugate de mână – **fără**:

- jocurile care au atins deja **timpul de joc țintă**,
- jocurile de pe **lista de excluderi** (implicit antitrișare/multiplayer),
- jocurile care mai pot fi **rambursate** (protecția rambursării, vezi mai jos),
- jocurile sărite de tine cu clic dreapta.

- **File deasupra listei timpului de joc:** *Toate*, *Rămase*, *Terminate* și *Sărite*, fiecare cu numărul ei de jocuri, la fel ca la Realizări și Pachete gratuite.
- **Mereu live:** un joc care își atinge ținta se mută singur din *Rămase* în *Gata*. Ordinea aleasă rămâne, iar Timp de joc și Realizări își țin minte fiecare propria filă.

## Țintă și limite

| Setare | Înțeles |
|---|---|
| Timp de joc țintă (`skip_above_hours`) | fiecare joc rulează până are atâtea ore (plus ~6 minute de siguranță), apoi se oprește. `0` = fără țintă |
| Ore pe joc (`hours_per_game`) | limita de sus pentru o rulare, `0` = fără limită |
| Jocuri deodată (`max_parallel`) | 1–32, implicit 30 |
| Ordine (`playtime_order`) | întâi cele mai puține ore rămase (implicit), cele mai multe rămase, nume A–Z / Z–A, aleatoriu |
| Felul țintei (`target_mode`) | `hours` = o singură țintă fixă, `price` = pe joc, până când **prețul pe oră** ajunge la un obiectiv (din 0.8.3) |

**Preț pe oră (0.8.3):** un joc care a costat 0,49 € rulează până când 0,49 € ÷ ore se rotunjește la 0,00 € → 98 h. O limită de sus (`price_max_hours`) ferește jocurile scumpe de mii de ore. Surse de preț: prețul Steam normal, prețul actual, cel mai mic preț din toate timpurile (IsThereAnyDeal, cheie gratuită proprie) sau prețurile tale (clic dreapta › *Setează prețul meu*, sau import CSV).

**Combinat (1.0.8):** `target_mode` = `combo` ține în idle jocurile cu preț până la obiectivul de preț pe oră și tot ce nu are preț (jocuri gratuite, aplicații, unelte) până la timpul de joc țintă fix. Cu timpul țintă 0 rulează doar jocurile cu preț.

**Idle cât le ia oamenilor să termine jocul (1.6.4, `target_mode` = `beat`):** fiecare joc rulează până are timpul de care au nevoie oamenii ca să îl termine: povestea, povestea cu extra sau 100 %. Un procent, ore în plus și o limită de jos și una de sus îl ajustează. De la IGDB, baza de date de jocuri a Twitch, cu propria ta cheie gratuită, sau de la tine: clic dreapta pe un joc sau import dintr-un fișier CSV. Timpii tăi au mereu întâietate. HowLongToBeat nu lasă programele să îi citească timpii, așa că meniul de clic dreapta îi deschide doar căutarea în browser.

**Schimbare din mers (1.0.8):** toate cele patru feluri de ținte (timp de joc fix, nesfârșit cu ambele valori 0, preț pe oră, combinat) pot fi comutate cât rulează Timpul de joc; programul întreabă întâi și apoi repornește doar jocurile pornite al căror timp rămas se schimbă.

## Locuri comune (timp de joc + realizări) (1.6.6)

Timpul de joc umple toate locurile. Când așteaptă jocuri cu realizări noi, se pun pe pauză atâtea jocuri de timp de joc câte sunt necesare, realizările se deblochează, iar locul se dă înapoi. Trebuie să ruleze ambele moduri.

- **Implicit oprit, totul reglabil:** numărul de locuri, care joc face loc (implicit cel mai departe de ținta lui), de la câte jocuri în așteptare încolo, protecție pentru jocurile aproape terminate, cât de repede se întoarce locul și o limită suplimentară pentru deblocări lente. Mai multe jocuri cu realizări deodată împrumută tot atâtea locuri. Jocurile puse pe pauză continuă primele (`slot_share*` în `config.json`).
- Dacă jocul care așteaptă este el însuși în idle, își folosește propriul loc.
- Toate cele 32 de locuri sunt ocupate: un joc pornit de tine nu înregistrează timp de joc. Micșorează numărul sau pornește pauza cât timp joci.

### Jocul potrivit face loc pentru Realizări (2.2.7)

- **Un joc aproape terminat nu mai așteaptă:** cât timp Timp de joc împrumută locuri pentru Realizări, pauză ia acum mereu jocul cel mai departe de ținta lui. După o repornire, de exemplu pentru o actualizare, un joc căruia îi mai rămâneau câteva minute putea să aștepte, în timp ce unul cu multe ore rămase rula mai departe. Acum cele două își schimbă locurile, iar jocul pus pe pauză continuă primul de îndată ce se eliberează un loc. Jocurile pornite manual de tine își păstrează locul.
- **Valoarea implicită pentru toți:** *Cel mai departe de ținta lui* este alegerea implicită pentru jocul care face loc, și la instalările noi. Dacă ai ales alt joc sau altă ordine în setări, rămâne așa și nu se schimbă nimic între ele.

## Liste de redare și doar jocuri plătite (2.0.8)

O listă de redare ține până la 32 de favorite. Un buton le pornește și rulează până le oprești. Steam nu numără mai mult de 32 de jocuri deodată.

- **Liste de redare:** pune până la 32 de jocuri preferate într-o listă cu nume, apasă un buton și ele rulează până le oprești. Câte liste vrei; un clic dreapta pe un joc îl adaugă la una.
- **Doar jocuri plătite:** Timp de joc ia atunci numai jocuri care au un preț, pe Steam sau introdus de tine. Jocurile gratuite, titlurile fără preț și jocurile împrumutate de la familie rămân pe dinafară.
- **Alegerea ta:** în loc să ruleze până le oprești, o listă poate merge și până la un număr de ore pe joc. Ordinea, jocurile simultane și lista de excluderi se pot seta pentru fiecare listă. Poți comuta în timp ce jocurile rulează.
- **Ce rulează:** *Toată biblioteca* / *Doar jocuri plătite* / *Liste de redare* → *Editează listele de redare …* → *Pornește asta acum*
- **Cât timp:**
  - până îl oprești
  - până când fiecare joc are X h
  - X h pe joc, apoi oprire
  - ținta din setări
- **Rulează și jocuri din lista de excluderi:** Atenție: în acea listă sunt jocuri online cu antitrișare, ca Counter-Strike 2. Rămân pe dinafară dacă nu vrei tu altfel.

## Jocurile gratuite și cele cumpărate intră în idle pe rând, iar tu alegi prima listă (3.0.3)

- **Două tabele, unul deasupra celuilalt:** la „Ce rulează” există acum „Întâi jocurile gratuite, apoi cele plătite” și „Întâi jocurile plătite, apoi cele gratuite”. Fiecare fel are tabelul lui, nu se amestecă niciodată. Cel de jos începe abia când cel de sus este gata. Ordinea aleasă de tine, de exemplu întâi cele mai aproape de țintă, este valabilă în fiecare tabel.
- **Doar un fel:** „Doar jocuri gratuite” este nou, alături de „Doar jocuri plătite”.
- **Rulează fiecare joc câteva minute:** niciun joc nu mai rămâne „niciodată jucat”. Fiecare rulează până are 5 minute, apoi pornește următorul. Minutele le stabilești tu (1 până la 600) la Setări → Timp de joc, iar asta merge doar pentru jocurile gratuite, doar pentru cele plătite sau pe rând, un fel după altul.
- **Lista pe care o vrei, imediat:** Setări → General → „Prima listă a unei vederi” hotărăște ce filă este aleasă când treci la Timp de joc, Realizări sau Pachete gratuite. Începe cu „Toate”, alege „Deschise” și nu mai trebuie să schimbi niciodată. Fiecare vedere poate fi altfel, iar aplicația de telefon se ține după ea.
- **Propriile tale reguli:** alege unde intră jocurile fără preț și cele împrumutate din familie și dacă tabelul de jos poate folosi locurile lăsate goale de cel de sus. Linia dintre tabele se poate trage.

## Ce joc astăzi? (2.8.0)

Zarul alege ceva din propria ta bibliotecă, ca să și joci o dată, nu doar să stai în idle. Tu hotărăști ce poate ieși.

- **Hotărăște zarul:** butonul nou de pe pagina Timp de joc trage la sorți unul până la șase jocuri și arată imaginea, orele tale, timpul de parcurgere și recenziile. De acolo joci sau instalezi, deschizi pagina din magazin, ții jocul în idle sau îl pui într-o listă de redare. „Niciodată” lasă un joc definitiv pe dinafară.
- **Contează doar joaca adevărată:** timpul ținut în idle de acest program se scade. Așa că un joc cu 100 de ore de idle pe care nu l-ai văzut niciodată contează tot ca „niciodată jucat cu adevărat”.
- **Zarul îl măsluiești tu:** jocuri noi, începute sau uitate, singur sau împreună, gen, timp de parcurgere, recenzii, instalate sau nu. La „Avansat” stabilești ce iese mai des, cât timp nu se repetă o propunere și condiții proprii ca la regulile colecțiilor.
- **Bine de știut:** timpii de parcurgere au nevoie de propria ta cheie IGDB gratuită. Jocurile cărora le lipsesc detaliile participă doar la cerere. Se pot scădea doar rulările în idle înregistrate de acest program, nu și cele ale altor instrumente.

## Mod de autodistrugere (2.6.6)

- **Toată biblioteca deodată, pe bune:** *Timp de joc → Ce rulează → Mod de autodistrugere* sau butonul roșu de pe prima pagină a aplicației de telefon. Un avertisment roșu ca focul arată câte jocuri sunt în cazul tău, iar „Pornește” rămâne blocat cel puțin 120 de secunde, pe PC și pe telefon. PC-ul măsoară el însuși timpul.
- **Un jurnal care supraviețuiește prăbușirii:** Fiecare rând ajunge direct pe disc: fiecare joc care pornește, plus memorie, procesor și handle-uri în fiecare secundă. După o prăbușire, aplicația arată cât a supraviețuit PC-ul tău, câte jocuri rulau și care a fost ultimul.
- **Plasa de siguranță:** Înainte de pornire, aplicația copiază setările, listele și bazele de date. „Oprește totul” funcționează mereu, și de pe telefon. Modul nu pornește și nu continuă niciodată singur după o prăbușire, o repornire sau o actualizare și nu deblochează realizări.
- Aceasta nu este o simulare. Timpul tău de joc s-ar putea să fie salvat, dar PC-ul poate îngheța sau se poate prăbuși cu un ecran albastru. Salvează tot și închide toate celelalte programe ÎNAINTE să pornești. Se știe că Steam numără 32 de jocuri deodată. Dacă numără mai multe, nu este dovedit. Jocurile excluse de tine, împrumutate sau pe care încă le-ai putea rambursa rămân pe dinafară.

### Modul autodistrugere: jocurile instalate pe bune, și niciun telefon nu îl poate porni (3.0.2)

- **Acum și pe bune:** la „Felul autodistrugerii” alegi ce pornește: „Toată biblioteca în idle” (ca înainte), „Toate jocurile instalate, pe bune” sau „Ambele: cele instalate pe bune, restul în idle”. Jocurile adevărate se deschid cu ferestre, grafică și sunet. Oprirea le închide, la nevoie forțat: progresul nesalvat se pierde.
- **Niciun telefon nu îl poate porni, nici măcar unul de administrator:** așa vine din fabrică. În locul avertismentului roșu, telefonul arată o pagină verde: „Uf, ce noroc ai avut! Modul acesta nu se poate porni de la distanță. PC-ul tău trăiește mai departe.” Doar PC-ul poate permite asta, cu „Telefoanele pot porni acest mod”. Oprirea merge mereu.
- **Dacă îl permiți, avertizează amândouă:** avertismentul roșu de pe telefon a rămas cum era. Îl arată și PC-ul, cu numele telefonului, cronometrul și un buton „Dezamorsează”.
- „Pe bune” înseamnă: Steam pornește jocul ca și cum ai fi apăsat Joacă. Programele, instrumentele și jocurile care mai au nevoie de o actualizare rămân afară, la fel și tot ce țin afară protecțiile. Jocurile care rulează prin alt launcher s-ar putea să trebuiască să le închizi tu.

## Pornești tu însuți al 33-lea joc (1.9.9)

- **Pornești tu însuți al 33-lea joc:** Steam numără cel mult 32 de jocuri deodată. Dacă idle-ul le folosește pe toate și mai pornești unul, o notificare Windows, aplicația de telefon și jurnalul îți spun acum asta, pentru că propriul tău joc s-ar putea să nu primească timp de joc.
- **Fă loc (opțional):** dacă vrei, jocul în idle cel mai departe de ținta lui se dă la o parte. Își păstrează orele și continuă de îndată ce îți închizi jocul. Care joc pleacă, de la câte jocuri încolo, cât de repede și cât de des ești anunțat: totul este reglabil.
- Steam numără cel mult 32 de jocuri deodată, așa că jocul tău s-ar putea să nu primească timp de joc. Windows poate reține mesajele cât rulează un joc pe tot ecranul; le găsești apoi în centrul de notificări.
- „Pauză cât timp joc eu însumi un joc” este pornit: atunci toate jocurile în idle iau oricum pauză.

### Rămâne la 32 de jocuri când pornești tu însuți unul (2.1.7)

- **Loc de la sine:** dacă pornești un joc când toate cele 32 de locuri sunt ocupate, jocul în idle cel mai departe de ținta lui se dă acum singur la o parte, de obicei în câteva secunde. Jocul tău și jocurile în idle fac din nou 32 împreună, iar lista arată asta. Când îți închizi jocul, cel în idle își continuă orele. Dacă „Pauză cât timp joc eu însumi un joc” este pornit, toate jocurile în idle iau pauză ca înainte.
- **Setările tale se mută și ele:** până acum programul doar te anunța, dacă nu schimbaseși asta. La prima pornire, fiecare instalare este trecută o dată pe „fă loc”. Dacă preferi doar mesajul, alege *Doar anunță-mă* în setări; alegerea aceea rămâne apoi.
- **Gata cu 33 după o actualizare:** după o repornire pentru o actualizare, Timp de joc dădea altui joc locul unui joc de realizări care încă rula, așa că o vreme rulau 33. Jocurile care merg mai departe peste o actualizare își păstrează acum locurile.

## Jocuri din familia Steam (1.6.9)

- **Vezi al cui este jocul:** jocurile pe care ți le împrumută familia Steam apar acum în bibliotecă împreună cu proprietarul lor. Un tabel arată cine câte are, împarte și împrumută și care dintre jocurile tale nu le poate juca familia și de ce.
- **Idle cu jocuri împrumutate este implicit oprit:** un joc împrumutat pornit ocupă un exemplar din familie. Odată pornit, programul lasă în pace jocurile pe care le-au jucat alții în ultimele 14 zile, dacă nu este liber un exemplar. Zilele, exemplarele, jocurile simultane și membrii de lăsat deoparte sunt reglabile, iar realizările au propriul comutator (`family_*` în `config.json`).
- **Comportament schimbat:** jocurile împrumutate pe care le aveai instalate mergeau înainte și ele, neobservate. Acum așteaptă până le dai voie. Pornirea manuală a unui singur joc merge mereu.
- **Doar citire:** programul nu invită pe nimeni, nu scoate pe nimeni și nu aprobă nimic. Are nevoie de conectarea la Steam, iar Steam nu spune cine joacă chiar acum. Până acum testat doar cu răspunsuri imitate, nu cu o familie adevărată.
- Realizările și timpul de joc contează pentru contul tău, nu pentru proprietar. Lasă în pace jocurile multiplayer cu antitrișare: o interdicție pentru trișare îl lovește și pe proprietar.
- Copiile contează: dacă familia deține mai multe copii decât au jucat recent alții, una este liberă și jocul are voie să ruleze.

## Cât timp rulează

- Lista arată fiecare joc cu *ore acum / țintă*, timpul rămas și starea (rulează, așteaptă, terminat).
- **Actualizarea automată** (implicit la fiecare 3 minute) reîncarcă biblioteca, așa că jocurile abia revendicate intră singure.
- **În așteptare:** când totul este gata, rularea așteaptă jocuri noi în loc să se încheie (`watch_for_new_games`).
- **Pauză cât timp joci** (0.7.2): dacă pornești tu însuți un joc adevărat, idle-ul ia pauză și continuă după aceea.
- **Joci pe alt dispozitiv** (1.5.2): Idle-ul ia pauză când un joc rulează pe Steam Deck-ul, laptopul sau al doilea PC al tău și continuă la două minute după ce îl închizi. Jocurile ținute în idle chiar de acest program nu contează niciodată, deși Steam le arată și pe ele ca „în joc”.
- **Clic dreapta** pe un joc: pornește-l doar pe acesta, sari peste el, deschide pagina din magazin, copiază AppID-ul, pune un preț propriu.

## Fir de alarmă: supraveghează timpul de joc (1.9.4)

- **Observă singură:** la fiecare 10 minute, aplicația întreabă Steam despre propriile ei ore. Ia cuvântul când nu se adaugă nimic timp de două ore deși rulează jocuri, când sunt lăsate pe dinafară jocuri anume sau când aplicația și Steam se despart cu mai mult de 3 ore. Mesajul ajunge în jurnal, pe PC și pe telefon, iar apoi urmează semnalul că totul este în regulă.
- **Aproape nicio alarmă falsă:** Steam raportează adesea târziu. De aceea contează doar timpul de rulare adevărat, o alarmă are nevoie de mai multe verificări la rând, o pauză, un PC adormit sau răspunsuri lipsă de la Steam iau așteptarea de la capăt, iar aplicația învață cât întârzie Steam de obicei.
- **Alegerea ta:** toate limitele sunt în setări, la „Fir de alarmă”. Este nevoie de cheia Steam Web API; jocurile împrumutate din familie nu pot fi verificate.

### Fir de alarmă: cât lipsește, de ce și cum se repară (2.8.6)

- **Gata cu „ceva nu este în regulă”:** firul de alarmă numește fiecare joc afectat, cu orele din aplicație, orele de la Steam, decalajul dintre ele și de când nu mai numără Steam. Dedesubt stă cauza probabilă, de exemplu o întrerupere a internetului cu orele ei, pe PC și pe telefon.
- **Repară dintr-o atingere:** „Repornește jocul” încheie jocul, îl pornește din nou și recuperează timpul lipsă. Cu „Repară singur” aplicația face asta fără tine, cel mult de două ori pentru un joc; apoi spune ce altceva ajută. Ambele se pot opri, iar pagina arată ce s-a reparat și dacă Steam numără din nou.
- **Alarmă mai devreme:** o actualizare a aplicației nu mai ia așteptarea de la capăt. Pentru un joc care s-a încheiat deja ajung 30 de minute lipsă pentru alarmă, în loc de trei ore. Ambele limite sunt în setări.

## Cădere de internet: rulează mai departe, compară după aceea (2.5.1)

- **Își păstrează calmul:** Când cade internetul, aplicația observă asta în loc să se plângă. Jocurile și realizările merg mai departe, doar Pachetele gratuite așteaptă. O dată pe minut (reglabil, 1–60) se uită dacă internetul s-a întors.
- **Listă de verificare după aceea:** De îndată ce PC-ul este din nou online, aplicația compară cu Steam dacă timpul de joc și realizările au ajuns și recuperează ce lipsește. Măsoară în loc să promită: Valve documentează că realizările sunt trimise mai târziu, dar nu spune nimic despre timpul de joc.
- **Panou de informare pe telefon:** Data viitoare când deschizi aplicația de telefon, un panou stă o dată deasupra ei: cât a lipsit PC-ul, ce a rulat mai departe și ce a ajuns. Un mesaj îți spune când PC-ul s-a întors și cum s-a încheiat comparația.
- **Alarma falsă a dispărut:** În timpul unei căderi, aplicația își lua propria conexiune de test drept un joc pornit de tine („Spacewar”) și repornea alt joc în fiecare minut.

### Bifează căderile de internet, caută-le mai târziu și vezi toate adresele IP (2.8.5)

- **Bifat înseamnă dispărut:** nota despre o întrerupere are un buton „Marchează ca citit”. După aceea dispare din prezentarea generală, pe PC și pe fiecare telefon. Înainte rămânea o zi întreagă.
- **Istoricul întreruperilor:** PC-ul notează când a lipsit internetul, cât timp și dacă după aceea a ajuns totul la Steam. PC-ul și telefonul îl arată la „Internet și adrese IP”, cu numărul, timpul total și cea mai lungă. Cât se păstrează, dacă se numără și întreruperile scurte și dacă se notează deloc hotărăști tu (*Setări → Cache*).
- **Ce dispozitiv are ce IP:** aceeași pagină arată adresele PC-ului și ale telefoanelor tale: rețeaua de acasă, rețeaua mobilă, VPN și adresa pe care o vede internetul, cu țara ei. O atingere copiază una. Adresa de pe internet vine de la Cloudflare; asta se poate opri.

## Protecție

- **Protecția rambursării** (0.6.3): jocurile cumpărate acum mai puțin de 14 zile **și** jucate mai puțin de 2 ore sunt lăsate în pace, ca idle-ul să nu te coste niciodată dreptul la rambursare.
- **Lista de excluderi:** jocurile cu antitrișare nu sunt pornite niciodată.
- Steam permite 32 de jocuri deodată pe cont; programul nu trece niciodată de asta.

## Repausul PC-ului (2.7.9)

PC-ul nu adoarme singur cât timp rulează ceva. Când totul este gata, poate intra în repaus la cerere.

- **Gata cu moțăitul:** cât timp rulează timpul de joc, realizările, pachetele gratuite sau cartonașele de schimb, PC-ul nu adoarme singur. Ecranul se poate stinge în continuare, iar în clipa în care se termină treaba, PC-ul poate dormi ca de obicei. Pe baterie este oprit.
- **Contează și o vânzare (3.2.8):** cât timp inventarul tău este pus în vânzare pe piață, PC-ul nici nu adoarme, nici nu se oprește singur.
- **Și apoi stingerea, la cerere:** când totul este gata, PC-ul poate intra în repaus, în hibernare sau se poate închide. Oprit implicit (*Setări → Repausul PC-ului*), iar după o dată se oprește din nou singur, dacă nu îl vrei de fiecare dată.
- **Nu se pierde nimic:** întâi nimeni nu trebuie să atingă mouse-ul și tastatura timp de 10 minute, apoi o fereastră în fața tuturor numără invers de la 2 minute: anulează, mai târziu sau acum. Niciun program nu este închis vreodată forțat; dacă ceva nu este salvat, Windows întreabă și PC-ul rămâne pornit.
- **Cu bun-simț:** așteaptă cât timp joci, cât timp alt program ține PC-ul treaz (film, descărcare) și, dacă vrei, la anumite ore. Rulările oprite de tine nu contează ca terminate. Îl anulează și „Oprește totul” de pe telefon.
- **Bine de știut:** închiderea capacului sau repausul ales de tine merg mereu. Pe Linux, închiderea PC-ului merge doar pe GNOME și KDE, pentru că alte medii desktop nu întreabă întâi programele deschise; macOS nu are hibernare.

## Invizibil pentru prieteni (3.2.9)

- Cât timp jocurile sunt în idle, Steam te arată prietenilor ca offline. Apoi revine starea ta veche. În profilul tău nu se schimbă nimic: orele și jocurile jucate recent rămân vizibile acolo, după cum permit setările tale de confidențialitate.
- **Ascuns înainte să pornească primul joc:** întâi se schimbă starea ta, apoi urmează jocurile. După ultimul joc îți revine starea veche, chiar dacă între timp programul s-a blocat sau a fost închis.
- **Oprit până îl pornești:** *Setări → Invizibil pentru prieteni*. Alegi invizibil sau offline, starea de după, pentru ce moduri și între ce ore. O stare pe care o schimbi tu rămâne.
- „Ca înainte” merge doar dacă Steam îi spune programului starea ta. Dacă nu, nu se ascunde nimic, iar jurnalul o spune. O stare fixă merge mereu.
- **Și pe Android și iPhone:** paginile pentru timp de joc și realizări arată dacă ești ascuns, iar „Arată-mă acum” sau „Ascunde-mă din nou” schimbă asta pentru această rulare. Și toate setările sunt pe telefon.
- Altfel primul joc așteaptă cel mult 12 secunde și pornește chiar dacă Steam nu cooperează. (*Pornește jocurile abia după ce sunt ascuns*)

## Prețuri plătite (3.3.0)

- Citește de la Steam istoricul tău de cumpărări, ca prețul pe oră să se bazeze pe ce ai plătit cu adevărat. Are nevoie de autentificarea web (sessionid și steamLoginSecure). Programul doar citește: nu cumpără și nu returnează niciodată nimic, iar lista rămâne pe acest PC.
- **Prețul pe oră socotește în sfârșit cu banii tăi:** alege „Ce am plătit cu adevărat (istoricul cumpărărilor)” ca sursă de preț, iar ținta și statisticile folosesc ce ai plătit la reducere în locul prețului întreg. Dacă programul nu recunoaște un nume, îi spui o dată ce joc este.
- Steam arată doar totalul unui coș. Programul îl împarte și marchează astfel de prețuri ca estimare (≈).
- **Rambursările la vedere:** Steam ia înapoi un joc în 14 zile și cu mai puțin de 2 ore de joc. Lista arată ultima zi, iar programul îți spune înainte să treacă sau când un astfel de joc s-a ieftinit mult. Hotărăști și apeși tu însuți în Steam.
- **Și pe Android și iPhone:** pagina „Prețuri plătite” din bibliotecă arată sume, cumpărături și termene, cu căutare și filtre. O văd doar telefoanele de administrator dacă nu alegi altceva pe PC, iar telefonul nu păstrează nimic.

## Cât costă idle-ul în curent (3.0.9)

- **O sumă clară în locul unei senzații:** pagina de statistici de pe PC și pagina *Timp de joc* de pe telefon arată cât costă idle-ul azi, în 7 zile, luna aceasta, anul acesta și în total. Contează și orele deja înregistrate. Multe jocuri deodată înseamnă tot un singur PC, așa că puterea lui se socotește o singură dată.
- **O estimare, și marcată ca atare:** programul nu poate măsura consumul. Începe cu valori obișnuite (60 W, 0,373 € pe kWh) și spune asta până le introduci pe ale tale. Dacă schimbi o valoare, trecutul este recalculat.
- **Dacă PC-ul este pornit oricum:** atunci contează doar cei câțiva wați în plus ai idle-ului, mereu sau la orele și în zilele alese de tine. Sunt posibile un al doilea preț pentru tariful de noapte și 30 de monede.

## Un singur buton oprește totul (1.9.7)

- **Oprește totul:** încheie cu un clic toată munca în desfășurare: jocuri, realizări, Pachete gratuite, cartonașe de schimb, căutări și descărcări. Programul rămâne deschis, iar pornirile automate se odihnesc până pornești tu ceva.
- **Oprește totul și ieși:** încheie totul curat, salvează și apoi închide programul de tot, cu tot ce este în fundal. Spre deosebire de X, nu se mută niciodată doar lângă ceas.
- **Alegerea ta:** ce se oprește, dacă întreabă întâi, cât se odihnesc pornirile automate și cât timp primesc jocurile ca să se închidă. Ambele butoane sunt și în meniul pictogramei de lângă ceas.

## 🏆 Vânător de ranguri (1.9.5)

- **Timp total de joc cu numărătoare inversă live:** pagina de statistici adună orele din toată biblioteca ta, offline, și numără la secundă până la următorul obiectiv: 10.000, 20.000, 50.000 … sau câte unul la fiecare 2.000 de ore, cum vrei. Numărătoarea inversă se mișcă doar cât timp rulează jocuri.
- **Ritmul tău adevărat:** programul măsoară câte ore se adună cu adevărat pe zi, în loc să presupună 32 de jocuri zi și noapte. Dacă ținta ta de timp de joc este atinsă înainte de următorul obiectiv, o spune. Vine și cu un titlu de rang, de la „Nou-venit” la „Stăpânul ceasurilor”.
- **Locul tău pe Steam Ladder (2.1.2):** cu propria ta cheie Steam Ladder îți vezi și rangul în lume, în regiune și în țară, și pe cine depășești următorul și când. Fără cheie, tot restul funcționează la fel. Cheia vine din contul tău de pe steamladder.com, este păstrată criptat și nu pleacă nicăieri altundeva. Singur, programul întreabă la fiecare 10 minute (reglabil, 3.0.0), mai des doar cu butonul, și pune lângă numere un link spre steamladder.com.
- **Vânător de ranguri: fiecare loc următor, și mult sub primii 100 (2.9.2):** Progres în fiecare zi: aplicația ține minte locul tău pe Steam Ladder la fiecare verificare. Lângă țară, regiune și lume vezi câte locuri ai câștigat față de ziua dinainte (sau de o săptămână, de o lună, de prima verificare). Locurile următoare: un tabel arată locurile imediat deasupra ta, câte ore cer și cam când ajungi acolo. Pașii, numărul de rânduri și comparația se pot regla, până la fiecare loc în parte. Numere în loc de nume: Steam Ladder îi spune aplicației doar numele primilor 100. Orele pentru locurile de sub ei sunt la început estimate și urmează urcarea ta reală după circa o zi. Ca locul tău să se miște cu adevărat, aplicația îi cere lui Steam Ladder să îți recitească profilul înainte de o verificare, cel mult la 4 ore; asta se poate opri.
- **O mică petrecere când timpul tău de joc total atinge un obiectiv, pe PC și pe telefon (3.0.7):** 20.000 de ore se împlinesc o singură dată: când timpul tău total de joc atinge un obiectiv, PC-ul și aplicația de telefon spun asta. Fiecare obiectiv este sărbătorit exact o dată, și după o repornire. Dacă l-ai depășit cu cel mult 7 zile înainte de această actualizare, petrecerea se recuperează. Nu stă în cale: o notă mică cu butonul „Arată imaginea”, nimic mai mult. Așteaptă cât timp joci tu însuți, iar noaptea până dimineața. O imagine de distribuit: orele tale, zilele fără pauză, data și numărul de jocuri, lată, pătrată sau verticală. Pe PC o salvezi sau o copiezi, pe telefon o distribui. Rămâne pe dispozitivul tău până o faci. Toate obiectivele atinse se păstrează la Obiective atinse. Obiectivele tale: 20.000 de ore sunt doar începutul. La Setări → Vânător de ranguri → Petrecere la un obiectiv introduci câte vrei, și cu nume, sau sărbătorești obiectivele numărătorii inverse. Se pot regla și confetti, orele de liniște, culorile și ce apare în imagine.
- **Întreabă din nou Steam Ladder dintr-o atingere, pe telefon și pe PC (3.0.0):** Un buton chiar lângă numere: „Întreabă din nou Steam Ladder” este pe telefon la Ore în total și în fereastra de pe PC sub locurile tale. Telefonul îi dă sarcina PC-ului, cheia rămâne acolo. Țara, regiunea și lumea deodată: la fiecare 10 minute PC-ul le încarcă pe toate trei. Comuți între ele la locurile următoare, fără o întrebare nouă. Ore noi la ore fixe: la ora 0, 4, 8, 12, 16 și 20 aplicația îi cere lui Steam Ladder să îți recitească profilul. Dacă refuză, aplicația încearcă din nou în fiecare minut. Prima dată așteaptă următoarea dintre aceste ore. Ambele intervale se pot regla. Limita la vedere: jos vezi câte din cele 1.000 de cereri pe oră a folosit această aplicație și de când poate citi Steam Ladder ore noi. Aplicația își numără propriile cereri, pentru că Steam Ladder nu spune asta. După „prea multe cereri” face pauză o oră.
- **Calculator de recuperare pentru clasamentul timpului de joc al unui joc (3.0.8):** Când treci de cine: introdu orele altor jucători, mai mulți deodată dacă vrei. Aplicația arată cât durează și în ce zi ești în față: dacă ei se opresc, dacă merg ca până acum și dacă îl rulează 24/7. Propriile tale ore sunt deja acolo. Un link în loc de tastat: lipește linkul către un profil Steam public, iar PC-ul ia orele și ritmul ultimelor două săptămâni chiar de la Steam. Pentru orele tastate, aplicația află ritmul imediat ce le introduci din nou o zi mai târziu. Spune și „niciodată”: un joc numără cel mult 24 de ore pe zi, așa că nimeni care îl rulează non-stop nu poate fi ajuns. Aplicația te avertizează și când ținta ta de timp de joc ar opri jocul înainte de asta. Unde se găsește: clic dreapta pe un joc din lista timpului de joc → „Recuperează în clasament …” sau butonul „Calculator de recuperare” de pe pagina de statistici. Telefonul arată rezultatul pe pagina jocului. Aplicația nu citește clasamentele jocurilor individuale de pe steamladder.com; un link le deschide.
- **Vânător de ranguri: locurile și orele într-o singură listă, iar cardurile cu numere sus (3.0.1):** O listă în loc de două: locurile următoare și obiectivele în ore stau într-o singură listă, sortată după ore. Fiecare rând arată locul și orele alături. La un obiectiv precum 20.000 h vezi și la ce loc duce (≈ = estimat). Mai ușor de citit de-a latul: fiecare al doilea rând este umbrit, iar rândul de sub mouse iese în evidență. Setări → Vânător de ranguri → Umbrește lista locurilor și obiectivelor oferă rânduri, coloane, ambele sau nimic. Întâi privirea de ansamblu: cardurile cu titluri, timpul total de joc, valoarea contului și realizările stau acum deasupra vânătorului de ranguri. Asta se poate opri (Arată cardurile cu cifre deasupra vânătorului de ranguri). Estimare mai bună: o urcare rapidă sau lentă nu mai strâmbă locurile apropiate de primele 100, iar fiecare rând folosește ritmul arătat deasupra listei.

### Compară doar jocurile plătite, ore live pe iPhone (2.4.9)

- **Două totaluri unul sub altul:** Vânătorul de ranguri arată acum un tabel cu toată biblioteca ta și cu doar jocurile plătite: ore, jocuri, ce rulează, ritm și următorul obiectiv. Ambele numără în fiecare secundă.
- **Un singur comutator pentru tot:** Titlul, numărătoarea inversă și tabelul de obiective comută între *Tot* și *Doar jocuri plătite*. Dacă jocurile care nu se mai vând contează ca plătite, tu hotărăști.
- **(2.7.3) Vedere nouă a totalului: „Steam numără”.** Lasă deoparte jocurile despre care Steam încă adună informații, pe PC și în aplicațiile de telefon, cu numărătoare inversă și obiective proprii. Atinge un rând pe telefon ca să comuți.
- **(2.7.6) Timp total de joc cu până la 20 de zecimale:** de la a patra în sus este împărțit în ore, minute, secunde, milisecunde și tot așa până la attosecunde. Numără live, pe PC și în aplicațiile de telefon.
- **Cinstit cu gluma:** Steam numără doar minute, programul numără mai departe de acolo. Ceasul lui se oprește la nanosecunde. Cele trei trepte de sub ele sunt pur spectacol, iar setarea spune asta.
- **(2.8.4) Numărătoare inversă fără dale:** timpul până la următorul obiectiv este scris acum ca timpul total de joc, pe un singur rând simplu: 3 zile · 21 h · 47 min · 49 s. Toată zona este mai compactă.
- **(2.8.4) Două obiective deodată:** lângă următorul obiectiv merge o a doua numărătoare inversă spre unul îndepărtat, 100.000 de ore dacă nu îl schimbi (*Setări → Vânător de ranguri → Al doilea obiectiv alături, în ore*, 0 = oprit). Într-o fereastră îngustă cele două stau una sub alta.
- **(2.8.4) Totalul în zile:** sub timpul total de joc citești „= 730,4 zile în total”. Este același timp convertit, nimic de adunat. Dacă vrei, este împărțit în zile, ore, minute și secunde, sau oprit (*Convertește timpul total de joc în zile, dedesubt*).
- **Aplicația pentru iPhone:** Orele totale arată două zecimale și numără live, cu același comutator pentru jocuri plătite.

## Timp estimat (ETA)

Programul învață cât de repede lucrează cu adevărat și când este de obicei pornit PC-ul tău. Ora de final este o dată adevărată. Ține mouse-ul pe cardul ETA ca să vezi cum a fost calculată.

**ETA total (toate modurile)** (1.0.7): banda de sus din Prezentarea generală îmbină Pachetele gratuite, Realizările și Timpul de joc. Ele merg în paralel, așa că totalul este clipa în care termină cel mai lent mod – *gâtul sticlei* –, nu suma. Jocurile revendicate sunt întâi deblocate și apoi ținute în idle; Realizările și Timpul de joc își împart cele 32 de locuri Steam. Când nu rulează nimic, arată dinainte pașii bifați la Pachete gratuite.
