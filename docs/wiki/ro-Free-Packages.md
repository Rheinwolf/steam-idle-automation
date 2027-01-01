# Pachete gratuite 🎁

Steam dăruiește regulat jocuri, DLC-uri și unelte („licențe gratuite”). Programul le găsește și le adaugă în contul tău – ca un colecționar care trece prin magazin și ia fiecare mostră gratuită.

## Conectare

Revendicarea are nevoie de o conectare la magazinul Steam (cookie-urile `sessionid` + `steamLoginSecure`).

1. Fila 🎁 → **🌐 Autentificare Steam**. Se deschide o fereastră mică de browser (Edge/Chrome/Brave).
2. Conectează-te ca de obicei (inclusiv Steam Guard). Fereastra se închide singură.
3. Cookie-urile sunt păstrate în `config.json`, criptate cu AES-256-GCM pe fiecare sistem (din 1.3.6; înainte, Windows le ținea în Credential Manager), niciodată ca text simplu. *Ține-mă minte* le reînnoiește în fundal la fiecare 24 de ore.
4. **Din 1.2.7** conectarea trece și peste actualizări și reporniri: când programul pornește fără cookie-uri, le citește în fundal din mini-browser (acesta își păstrează propria conectare Steam). Închiderea ferestrei de conectare înseamnă *anulat*.
5. **Reînnoită la timp:** cu până la trei ore înainte să expire conectarea Steam, programul ia una proaspătă în fundal, fără să întrerupă Pachetele gratuite. Pentru asta bifează o dată *Ține-mă minte* când te conectezi. Fereastra mică de browser este închisă acum cum trebuie, așa că autentificarea chiar se păstrează. **Așteaptă doar Pachetele gratuite:** dacă totuși trebuie să te conectezi din nou, timpul de joc și realizările merg mai departe. După conectare, Pachetele gratuite continuă cu același pachet. Niciun mesaj nu mai ține în loc tot programul. (2.0.0)

## Căutare și filtre

- Tipuri: jocuri, demo-uri (implicit oprite), DLC, software, coloane sonore, moduri.
- Doar cu realizări (pornit), doar cu cartonașe de schimb, termen de căutare.
- **Doar oferte gratuite** (`free_only_promos`): doar oferte de -100 % pe timp limitat, fără free-to-play.
- **Doar lista de dorințe**, sare peste aplicațiile ignorate, sare peste ce ai deja.
- Lipește o listă de SubID-uri de la **SteamDB**.

### Filtru fin pentru Pachete gratuite (1.5.1)

- **Filtrează după evaluare, etichete și limbă:** Pachetele gratuite pot fi restrânse după evaluarea minimă (partea de recenzii pozitive, numărul minim de recenzii), etichete dorite și nedorite și limbi, dacă vrei doar cu sunet complet. Pentru DLC-uri și demo-uri fără recenzii proprii contează evaluarea jocului de bază. Nimic nu este aruncat: slăbește filtrul și titlurile revin imediat.
- **Testele de joc sunt un tip aparte:** implicit oprite. La testele deschise te alături direct, cele închise sunt doar solicitate, dacă permiți asta. Nu se pun la limita de activări Steam.
- **Revendicarea ia pauză cât timp joci:** când rulează un joc pe care nu l-a pornit programul, revendicarea așteaptă și continuă după ce îl închizi, dacă vrei abia după câteva minute în plus. Implicit pornit.
- **După actualizare:** catalogul întreabă Steam o dată despre limbile tuturor titlurilor (aproximativ 25 de minute, în fundal). Toate opțiunile sunt în `config.json` (`free_*`).

### Pachete gratuite noi, live de la Steam (1.8.4)

- **Minute în loc de următoarea căutare:** Steam ține o listă publică cu tot ce se schimbă în magazinul lui. Programul o citește acum la fiecare cinci minute, iar un pachet gratuit nou trece în fruntea cozii la Pachete gratuite, înaintea miilor care așteaptă deja. Până acum apărea abia când era căutată din nou toată lista.
- **Fără autentificare:** lista este citită anonim, fără contul, numele sau parola ta. Doar revendicarea are nevoie de conectarea ta la Steam, ca înainte.
- **Gratuit, dar încă nelansat:** asemenea pachete sunt ținute minte și adăugate de îndată ce sunt lansate. Ce s-a pierdut cât programul era închis este recuperat la următoarea pornire.
- **Și catalogul Steam rămâne proaspăt:** aceeași listă numește fiecare joc, DLC și demo care tocmai s-a schimbat. Cu catalogul Steam pornit, programul le caută în magazin și scrie răspunsurile direct în cache: preț, reducere, data lansării, recenzii, titluri noi. Actualizarea obișnuită a catalogului rămâne pornită pentru ce nu mai acoperă lista Steam.
- **Tu hotărăști:** nouă opțiuni în caseta nouă *Live de la Steam* de la Pachete gratuite: cât de des, ce trece în față, ce se anunță, dacă descoperirile sunt revendicate imediat chiar și când Pachetele gratuite nu rulează (implicit oprit) și cât timp se ține minte totul.

### Fiecare joc își aduce și DLC-urile gratuite (2.4.6)

- **Întâi jocul, DLC-urile imediat după el:** De fiecare dată când este adăugat un joc, programul întreabă Steam care dintre DLC-urile lui sunt gratuite și le pune următoarele la rând. Astfel jocul de bază este deja acolo, iar „are nevoie de jocul de bază” nu li se mai întâmplă.
- **Jocuri pe care le ai deja:** Sunt parcurse în fundal și din nou după 14 zile. Ce se găsește stă în listă cu numărul lui de realizări. Tot ce costă bani este lăsat deoparte.
- **Gratuit, dar numai prin Steam:** Unele DLC-uri gratuite nu au pachet pe web, așa că le poate adăuga doar Steam însuși. Lista le ține la *Sărite*, un clic dreapta le deschide în Steam, iar la cerere programul o face singur.
- **Alegerea ta:** Nouă opțiuni în caseta nouă *DLC-uri gratuite pentru jocurile tale*: care jocuri, ce trece în față, ce se adaugă fără *Pornește*, mesajele și cât de des se caută din nou.

### „19 încă neîncărcate”, deși totul era acolo (2.4.7)

- **Numărat corect:** Pachetele din fluxul live și DLC-urile gratuite erau în listă, dar nu și în numărul *încărcate*. Așa că pagina cerea pachete pe care niciun clic nu le putea încărca. Acum contează tot ce este în listă, iar ceva lipsește doar cât timp căutarea chiar nu s-a încheiat.
- ***Încarcă TOATE* răspunde:** Cât timp se adăugau pachete sau programul aștepta după Steam, un clic pe el nu arăta nimic. Acum un mesaj scurt spune rezultatul.

### Fereastra stătea pe loc, deși era ocupat doar fundalul (2.5.3)

- **Pachete gratuite:** Pagina citea iar și iar lunga listă de pachete a lui Steam chiar în fereastră. Acum asta se întâmplă în fundal și numai când Steam a schimbat lista.
- **Inventar și statistici:** Prețurile după taxe sunt calculate o dată pe preț, nu o dată pe rând. Statisticile sunt numărate pe lângă fereastră.
- **Niciun joc pierdut la o actualizare:** Dacă Windows sau un program de curățenie golise folderul temporar, unele jocuri nu puteau fi predate versiunii noi. Folderul este acum pur și simplu creat din nou.
- **Jurnalul numește vinovatul:** Dacă fereastra nu răspunde mai mult de 1,5 secunde, jurnalul notează și ce altă parte a programului era ocupată.

## Verificări înainte de revendicare (0.6.2)

Programul întreabă Steam ce ai deja, ce este pe lista ta de dorințe și pe cea de ignorate și sare peste pachetele pe care Steam le-ar refuza oricum (DLC fără jocul de bază, fără pagină în magazin). Economisește timp și activări.

**DLC, coloane sonore și moduri (0.9.2):** jocul de bază vine din datele magazinului Steam sau, la modurile comunității, de pe pagina din magazin. Steam refuză un asemenea pachet fără jocul lui de bază cu un HTTP 500 gol; programul verifică atunci magazinul, sare definitiv peste pachet (*are nevoie de jocul de bază …*) și nu socotește asta drept semn de pauză.

**Din catalog** (1.2.0): cu *Pune în cache tot catalogul Steam* pornit, jocul de bază și verificarea plătit/gratuit vin întâi din catalog, iar aplicațiile gratuite din catalog pe care încă nu le ai (0 € cu pachet, free-to-play) sunt adăugate la listă.

**Pachete gratuite: jocuri de bază gratuite, jocuri plătite, buton de reîncercare (0.9.3):**

- **Întâi jocul de bază gratuit:** când un DLC are nevoie de un joc de bază care este și el gratuit (free-to-play sau dăruit cu -100 %), programul adaugă întâi jocul de bază și apoi DLC-ul, în loc să sară definitiv peste DLC. Unele jocuri free-to-play (de exemplu *Simutrans*) pot fi adăugate doar în clientul Steam – atunci DLC-ul o spune, iar clic dreapta › *Adaugă jocul de bază în Steam (client)* deschide fereastra de instalare Steam (închide-o pur și simplu, jocul rămâne în biblioteca ta).
- **Săriturile revin singure:** DLC-urile care așteaptă un joc de bază se întorc la *Rămase* de îndată ce ai jocul de bază.
- **Jocurile plătite nu mai sunt încercate:** căutarea „gratuit” a lui Steam listează și jocuri aflate în weekend gratuit sau în probă (de exemplu *Battlefield 6* la 17,49 €). Acum sunt sărite cu *Costă bani* înainte ca programul să caute măcar o licență.
- **Butonul de reîncercare, reparat:** *Reîncearcă cele sărite ▾* deschide un meniu: toate pachetele sărite (în afară de cele pe care le ai deja și cele sărite manual) sau un singur fel de săritură, fiecare cu numărul lui. Înainte lua înapoi doar pachetele „refuzate”, așa că părea că nu face nimic. Săriturile „Costă bani” sunt verificate din nou după o săptămână.

**Reîncearcă realizările protejate, o reîncărcare adevărată a Pachetelor gratuite, marcajul rândului (0.9.4):**

- **🔄 Reîncarcă o ia cu adevărat de la zero:** un dialog scurt întreabă ce să golească: cache-ul căutării (listă, total, numere de realizări), cache-ul cu detaliile aplicațiilor (prețuri, jocuri de bază), săriturile automate (costă bani, lipsește jocul de bază, niciun pachet gratuit …) și, dacă vrei, propriile tale sărituri manuale. Alegerea este ținută minte. Titlurile deja adăugate rămân mereu. Contoarele încep de la 0 și cresc din nou cât timp este căutat tot magazinul. *⚡ Încarcă TOATE*, în schimb, păstrează totul și doar continuă de unde s-a oprit ultima căutare.
- **Marcajul rândului dispare:** un clic oriunde în afara unei liste (deasupra ei, pe un buton, în altă listă) sau pe o parte goală a listei înlătură acum rândul marcat. Alegerea unei intrări dintr-un meniu de clic dreapta îl păstrează.

**Contoare în timpul căutării, ferestre pe monitorul potrivit (0.9.7):**

- **Contoare cât timp merge căutarea:** *Încărcate / Total* arată totalul Steam cu un *~* până când este încărcată fiecare pagină (Steam doar îl estimează), iar *rămase* numără doar titlurile deja încărcate – același număr ca fila *Rămase*, de exemplu *10.530 rămase · ~13.104 încă neîncărcate*. Înainte, titlurile încă neîncărcate erau socotite rămase (23.634 în loc de 10.530). Rândul de progres spune *Încărcate: 11.600 / ~24.704*.
- **Ferestrele se deschid pe monitorul potrivit:** ferestrele suplimentare (dialogul Reîncarcă, istoricul, curățarea licențelor …) și casetele de mesaj se deschid centrat peste fereastra programului, pe același monitor. Înainte, Windows le punea în stânga sus pe monitorul principal – cu programul pe ecran complet pe un al doilea monitor, asta arăta ca o prăbușire.

**Un motiv clar în loc de „niciun SubID gratuit” (0.9.8):**

- **Motive clare în loc de „niciun SubID gratuit”:** când o pagină din magazin nu oferă nimic de adăugat, lista spune acum de ce: *costă bani (17,49€, -75%)* la jocurile care sunt doar reduse sau au un weekend gratuit, *Acces timpuriu fără opțiune de cumpărare – nu se mai vinde jucătorilor noi*, *scos de la vânzare*, *încă nelansat (în curând)*, *gratuit de jucat numai prin clientul Steam* sau *nicio opțiune de cumpărare pe pagina din magazin – scos sau nu se vinde în regiunea ta*. Titlurile plătite ajung în grupul *costă bani* și sunt verificate din nou după o săptămână.
- Intrările sărite înainte își păstrează textul vechi până folosești *Reîncearcă cele sărite*.

**Acces timpuriu, teste închise, limita o hotărăște Steam (1.0.0):**

- **Accesul timpuriu este recunoscut acum:** 0.9.8 încă scria „niciun SubID gratuit” la Idle Medieval Tavern. Motivul: fiecare pagină din magazinul Steam poartă o regulă de stil care pomenește caseta de cumpărare, chiar și când pagina nu are niciuna, iar verificarea o lua drept una. Acum contează doar o casetă de cumpărare adevărată, așa că lista spune *Acces timpuriu fără opțiune de cumpărare – nu se mai vinde jucătorilor noi*. Când `/api/appdetails` nu știe nimic despre o aplicație (jocuri scoase de la vânzare), se citește și pagina din magazin, în loc de „nicio pagină în magazin pentru contul tău”.
- **Teste de joc închise:** Gridiron, NightSpawn și pagini asemănătoare oferă doar *Request access* – lista spune acum *test de joc închis – doar prin „Request access” de pe pagina din magazin*.
- **Steam hotărăște limita, nu contorul nostru:** propriul contor (aproximativ 30 la 90 de minute) doar ghicește limita Steam; adăugările manuale și cealaltă aplicație îl pot face să o ia înainte (arăta 32/30, deși adăugarea manuală încă mergea). Când spune „plin”, următorul pachet este încercat totuși: dacă Steam îl acceptă, de atunci hotărăște Steam, până când anunță el însuși limita; abia atunci începe pauza de așteptare.

**Ordinea revendicării = ordinea din listă (1.0.3):**

- **Întâi se ia capul vizibil al listei:** cu *Căutarea în magazin: cele mai noi* și lista sortată după realizări, revendicarea lua cele mai noi titluri (adesea fără număr cunoscut de realizări, deci mult mai jos în listă), iar capul listei nu se mișca niciodată. Acum ia pachetele exact în ordinea arătată de listă: titlul de sus este verificat, adăugat și părăsește lista *Rămase*, apoi urcă următorul.

**Pagină de conectare deși ești conectat = limită de activări (1.0.5):**

- **Fără „sesiune expirată” falsă:** după aproximativ 30 de revendicări în câteva minute, Steam răspundea la următoarele trimițându-le la pagina lui de conectare – deși autentificarea era în regulă (verificarea spunea de fiecare dată *autentificat*). Aplicația lua asta drept o sesiune expirată, o reînnoia iar și iar și cerea în final cookie-uri noi. Acum verifică autentificarea: conectat și totuși trimis la pagina de conectare = limita de activări Steam, deci începe pauza de așteptare normală, iar sesiunea este lăsată în pace.

## Limita Steam

Steam permite aproximativ **30 de activări la 90 de minute** (fereastră mobilă). Programul le numără singur (`free_window_limit` / `free_window_minutes`, reglabile) și așteaptă în timpul pauzei (implicit 91 de minute), în loc să bată întruna la ușa lui Steam.

## Erorile explicate

Fiecare răspuns Steam (toate cele 84 de coduri de rezultat al cumpărării) este arătat pe înțeles, grupat (limită, deja în cont, blocare regională, …). **HTTP 403 cu o autentificare valabilă** = acest pachet este blocat și este sărit. Dacă un pachet este refuzat, hotărăsc altele alese la întâmplare (`free_random_checks`, implicit 2): dacă trece unul, pachetul refuzat este sărit, altfel programul face pauză. Clic dreapta › *Sari* / *Încearcă din nou* de mână.

**Fără internet (0.8.9):** dacă Steam nu poate fi găsit deloc, asta nu este socotită drept refuz. Programul arată *fără internet*, așteaptă până revine legătura și apoi reîncearcă același pachet. Așa că penele de rețea nu declanșează niciodată o pauză sau o sărire automată.

## Doar revendicare (din 1.0.5)

*Pornește* doar revendică pachete. Cu bucla nesfârșită (`pipeline_loop`) pornită, pachetele următoare sunt aduse automat după pauză. Realizările și Timpul de joc se pornesc separat, în filele lor; fostul lanț automat (reîncarcă biblioteca → realizări → timp de joc) a fost scos în 1.0.5.

## Paznic (0.6.9)

Caută la fiecare N ore oferte gratuite noi (`free_watch_hours`, 0 = oprit) și le revendică (sau doar le anunță).

## Curăță licențele gratuite (0.7.0)

Listează licențele gratuite din contul tău cu tipul (joc, demo, DLC, software) și realizările. Scoate-le pe cele pe care nu le vrei (de ex. toate demo-urile). **Jocurile cu realizări sunt protejate** implicit.

**De ce arătau Pachetele gratuite dintr-odată ~29.000 de intrări în loc de ~24.700?** Până la 1.4.4, catalogul întregului Steam adăuga aproximativ 4.600 de jocuri anunțate, dar nelansate (*În curând*), pe care Steam le numește gratuite. Nu au fost adăugate demo-uri. Din 1.4.5 ele rămân în cache și apar abia după lansare.

## Jocuri gratuite în alte magazine (2.6.4)

Se uită ce oferă gratuit Epic, GOG și Prime Gaming și îți spune. Nu ai nevoie de autentificare la aceste magazine și nimic nu este revendicat în locul tău: butonul deschide pagina magazinului, restul îți revine ție. Prime cere un abonament Amazon Prime plătit, iar Amazon nu spune o dată de sfârșit.

- **O singură listă pentru trei magazine:** *Pachete gratuite → Epic, GOG, Prime* arată ce dăruiesc chiar acum Epic, GOG și Prime Gaming, până când și ce a fost anunțat. Un clic deschide pagina din magazin.
- **Îți spune la timp:** Jocurile gratuite noi sunt anunțate pe PC, pe telefon și, dacă vrei, pe Discord și altele asemenea. La „Avansat” poți adăuga un memento înainte de sfârșit și jocurile anunțate. Ce bifezi nu mai este pomenit niciodată.
- **Fără conectare, fără revendicare:** Aplicația citește doar pagini publice ale magazinelor. Să iei jocul rămâne treaba ta; gândește-te la ea ca la prietenul care strigă „pizza gratis”, dar nu ți-o cară acasă.
- **Sincer despre Prime:** Amazon spune doar ziua în care începe un joc, niciodată sfârșitul, așa că lista zice „sfârșit neprecizat”. Jocurile Prime cer un abonament Amazon Prime plătit.
