# Jurnalul modificărilor – Steam Idle Automation (aplicația pentru PC)

> 🌍 [English](../../CHANGELOG-Python.md) · Română

O versiune care lipsește aici nu conține schimbări la acest program.

## [4.1.4] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [4.1.3] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [4.1.2] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [4.1.1] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [4.1.0] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [4.0.9] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [4.0.8] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [4.0.7] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +4 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [4.0.6] – 2027-01-02

### Adăugat – Demo-urile rămân afară și au propria bifă
- **Aplicații, instrumente și demo-uri separat:** peste tot unde se alegeau împreună, fiecare are acum propria bifă. Demo-urile sunt oprite implicit, iar o mică notă apare când ceva le pornește.
- **O verificare adevărată:** datele Steam spun ce este un demo, nu numele. Cât timp demo-urile sunt oprite, niciunul nu primește timp de joc, oricum ar fi pornit. Și titlurile pe care Steam nu le încadrează așteaptă, iar tu vezi câte sunt.
- **Pachete gratuite:** fiecare pachet este verificat înainte de adăugare, ca să se știe dacă este un demo.
- **Teste:** +15 (`tests/test_demo_check.py`)

## [4.0.5] – 2027-01-02

### Reparat – Programul nu se mai blochează
- **Fără blocaje:** începând cu v4.0.0, nodul viu și încărcarea imaginilor jocurilor se puteau aștepta unul pe altul la nesfârșit. Fereastra îngheța, procesorul lucra aproape de 100 %, iar aplicația de telefon credea că PC-ul este offline. Acum niciunul nu îl mai așteaptă pe celălalt.
- **Ați oprit nodul din această cauză?** Îl puteți porni din nou.
- **Teste:** +2 (`tests/test_picture_standstill.py`)

## [4.0.4] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [4.0.3] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +5 (`tests/test_break_it.py`)

## [4.0.2] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +12 (`tests/test_version_news.py`, `tests/test_remote_relay.py`)

## [4.0.1] – 2027-01-02

### Adăugat – Cumpără cartonașele lipsă: termină seturile începute și vezi ce aduc pentru nivelul tău Steam
- **Întâi ce este deja început:** lista arată acum doar ce îi lipsește următoarei insigne din fiecare set, așa că din 22 de cartonașe pe set rămân doar câteva. Calculul până la nivelul de insignă ales este la o atingere distanță.
- **Sortează cum vrei:** cele mai puține cartonașe lipsă, cele mai ieftine, cele mai jucate sau după nume, acum și pe telefon.
- **Ce aduce:** pagina spune câte insigne și cam câți bani cere următorul nivel Steam și câte XP dau împreună toate seturile deschise. Seturile complete și cartonașele care mai pot pica gratuit sunt numărate separat.
- **Teste:** +9 (`tests/test_card_buy.py`, `tests/test_card_round.py`, `tests/test_steam_level.py`, `tests/test_qt_card_buy.py`)

## [4.0.0] – 2027-01-02

### Adăugat – Nod viu în prezentarea generală
- **O privire arată ce rulează:** fiecare joc care rulează este un punct de lumină ce călătorește pe firele de oțel, portocaliu pentru ore și albastru pentru realizări. Un punct verde este pe drum cât timp se adaugă pachete gratuite. Cât timp rulează ceva, nodul însuși se leagănă în spațiu; dacă nu rulează nimic, stă nemișcat ca oțelul rece și nu consumă putere de calcul.
- **Noutățile vin ca lumină:** fiecare realizare nouă trimite un inel de lumină albastru prin tot nodul, fiecare pachet gratuit nou unul verde.
- **Tu alegi:** în setări, la „Design”, nodul se poate mișca, poate sta pe loc sau poate fi oprit. Într-o fereastră mică se mută în caseta „Rulează acum”, așa că lista nu pierde niciun rând.
- **Teste:** +20 (`tests/test_qt_knot.py`)

## [3.9.9] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.9.8] – 2027-01-02

### Reparat – Cumpără cartonașele lipsă: PC-ul citește prețurile tuturor seturilor
- **Toate, nu doar primele zece:** PC-ul citește acum treptat prețurile tuturor seturilor potrivite, fie că telefonul este deschis sau nu. Întreabă Steam destul de încet, așa că o listă lungă durează câteva ore. După o repornire continuă de unde a rămas.
- **Un preț vechi rămâne vizibil, cu data lui:** înainte dispărea după șase ore și devenea din nou „preț necunoscut”. Coșul tot nu este umplut niciodată după prețuri vechi; PC-ul întreabă mai întâi din nou Steam.
- **Vezi cât a ajuns:** PC-ul și telefonul arată, de exemplu, „120 din 507” și spun de ce lipsește încă un preț.
- **Teste:** +24 (`tests/test_card_round.py`, `tests/test_qt_card_buy.py`)

## [3.9.7] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.9.6] – 2027-01-02

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.9.5] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.9.4] – 2027-01-01

### Reparat – Fereastra rămâne la îndemână când monitoarele se opresc și pornesc
- **Înapoi la locul ei:** când monitoarele se opresc sau pornesc, Windows aruncă fereastra dintr-o parte în alta. La aproximativ trei secunde după ce lucrurile se liniștesc, programul o pune la loc unde era, pe același monitor.
- **Bara de titlu rămâne pe ecran:** unele pagini făceau fereastra mai înaltă decât monitorul, iar ea creștea în sus până când nimeni nu mai ajungea la bara de titlu. Acum nicio pagină nu mai poate face asta.
- **F11 ținută apăsat contează o dată:** înainte comuta de până la 31 de ori pe secundă între ecran complet și fereastră, iar bara de activități pâlpâia odată cu ea.
- **Teste:** +12 (`tests/test_in_reach.py`)

## [3.9.3] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.9.2] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.9.1] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.9.0] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.8.9] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.8.8] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.8.7] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.8.6] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.8.5] – 2027-01-01

### Adăugat – Douăsprezece lucruri mici din fereastra veche au revenit
- **Întreabă înainte să doară:** „Șterge profilul de autentificare” întreabă acum întâi. Iar dacă ștergi catalogul Steam, întrebarea spune dinainte că reîncărcarea durează circa o jumătate de oră.
- **Spune ce nu merge:** dacă setările nu pot fi salvate, rămâne un mesaj până reușește, iar programul încearcă din nou în fiecare minut. Jurnalul spune acum când trece o rulare în așteptare și de ce o pornire mai așteaptă prețuri sau timpi de parcurgere.
- **Free Packages:** oprește „Folosește căutarea din magazinul Steam” la „Tipuri” și se parcurge doar lista ta SteamDB lipită. Sub listă vezi ce rânduri sunt pe ecran.
- **Explicații și o tastă:** indiciile au revenit la butoanele de pornire, la copiile de siguranță, în căutarea din magazin și deasupra pictogramei de lângă ceas. Tasta Delete scoate un joc dintr-o listă de redare, iar jurnalul notează din nou mai multe schimbări.
- **Teste:** +14 (`tests/test_qt_back_from_tk.py`, `tests/test_qt_playlists.py`)

## [3.8.4] – 2027-01-01

### Adăugat – Tu stabilești câte pachete aleatorii se verifică după un refuz
- **Pachete aleatorii de verificat după un refuz:** după un refuz hotărăsc 1, 2, 3, 5 sau 10 pachete aleatorii sau atâtea câte este nevoie până merge unul. Începe la 2. Găsești opțiunea la Setări › Free Packages.
- **Un comutator în loc de trei:** „Până merge unul” încearcă mai departe și în timpul pauzei, la intervale tot mai mari, de la 1 la 10 minute, și mereu cu alt pachet. Înlocuiește vechiul test din timpul pauzei, intervalul lui și săritul automat după eșecuri.
- **Teste:** +5 (`tests/test_random_checks.py`)

## [3.8.3] – 2027-01-01

### Reparat – Un pachet refuzat nu mai ține pe loc toate celelalte pachete gratuite
- **Coada se mișcă din nou:** dacă Steam refuza un pachet, programul întreba a doua oară de motiv, ajungea pe o pagină de autentificare și lua asta drept limita de activări Steam. Acum contează primul răspuns al lui Steam. După un refuz hotărăsc două pachete aleatorii: dacă trece unul, se renunță doar la pachetul refuzat; dacă nu, programul face pauză. Fiecare verificare trage la sorți altele.
- **Cuvintele lui Steam au revenit:** pachetul arată ce a spus cu adevărat Steam. Dacă lipsește produsul de bază, pachetul trece imediat la „Sărite”, fără pauză.
- **Teste:** +12 (`tests/test_claim_dead_package.py`)

## [3.8.2] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.8.1] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.8.0] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.7.9] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.7.8] – 2027-01-01

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [3.7.7] – 2026-12-31

### Reparat – Ecranul complet are o ieșire la vedere, iar o a doua pornire nu deschide un al doilea program
- **O ușă cu clanță:** după F11, butonul de maximizare doar comuta între ecran complet și maximizat. Acum bara de titlu arată „Ieși din ecranul complet”. Și Esc, un dublu clic, butonul de maximizare și trasul de bara de titlu te scot afară, înapoi la mărimea de dinainte.
- **Unul ajunge:** dacă programul rulează deja, încă o pornire îi aduce fereastra în față în loc să deschidă un al doilea program, care ar porni aceleași jocuri încă o dată. Dacă tocmai se închide, cel nou așteaptă. Jurnalul spune acum cine l-a pornit și cum se schimbă fereastra.
- **Gata cu micșorarea:** o fereastră închisă maximizată pierdea aproximativ 16 pixeli la fiecare pornire. Acum își păstrează mărimea.
- **Teste:** +19 (`tests/test_full_screen.py`, `tests/test_one_window.py`, `tests/test_qt_background.py`)

## [3.7.6] – 2026-12-31

### Schimbat – Fiecare listă umple fereastra, oricât de mare ar fi
- **Fără spațiu mort:** fiecare listă mare merge acum până la marginea de jos, la Timp de joc, Realizări, Pachete gratuite și pe toate celelalte pagini, la orice mărime a ferestrei. Până acum, cea mai plină pagină dădea înălțimea pentru celelalte, iar sub ele rămânea pământ nelucrat.
- **Zoomul rămâne înăuntru:** mai mare sau mai mic schimbă doar rândurile, textul și imaginile. Rama listei nu se mișcă. Rândurile tot nu sunt tăiate niciodată la jumătate.
- **Cu trei opțiuni mai puțin:** aceeași înălțime, ce liste o împart și un număr fix de rânduri au dispărut. Valorile vechi din setările tale nu mai fac nimic.
- **Teste:** +2, −4 (`tests/test_list_size.py`)

## [3.7.5] – 2026-12-31

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +9 (`tests/test_card_farming.py`, `tests/test_card_buy.py`, `tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.7.4] – 2026-12-31

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +2 (`tests/test_readme_badges.py`, `tests/test_roadmap.py`)

## [3.7.3] – 2026-12-31

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +6 (`tests/test_phone_login.py`, `tests/test_login_pause.py`, `tests/test_steam_login.py`)

## [3.7.2] – 2026-12-31

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +4 (`tests/test_eta_text.py`, `tests/test_qt_tools.py`)

## [3.7.1] – 2026-12-31

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +11 (`tests/test_remote_live.py`)

## [3.6.8] – 2026-12-31

### Reparat – Actualizările silențioase păstrează scurtătura de pe desktop, un Setup eșuat o spune
- **Desktopul tău rămâne cum este:** când Setup-ul pentru Windows rulează fără fereastră, de exemplu dintr-un script sau dintr-un manager de pachete, o actualizare nu mai șterge scurtătura de pe desktop. Nici una ștearsă de tine nu revine. Actualizările din interiorul programului nu au avut niciodată acest cusur.
- **Unui eșec i se spune eșec:** dacă instalarea nu reușește, Setup-ul pentru Windows fără fereastră se încheie acum cu un cod de eroare în loc să anunțe succes. Fereastra Setup-ului de pe Linux face la fel.

- **Teste:** +4 (`tests/test_combo_installer.py`, `tests/test_desktop_setups.py`)

## [3.6.7] – 2026-12-31

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +31 (`tests/test_game_night.py`, `tests/test_qt_night.py`)

## [3.6.6] – 2026-12-30

### Adăugat – Zarul fonturilor: alt font la fiecare câteva minute, ore, zile, săptămâni sau luni
- **O surpriză după program:** cu „Schimbă fontul la întâmplare” de la „Fonturi”, fereastra trage la sorți un font nou la fiecare 20 de minute, la fiecare 3 zile sau o dată pe lună, cum vrei. Este oprit până îl pornești tu.
- **Regulile tale:** alege ce fonturi participă (incluse, favorite, cele de pe acest PC sau toate), ce feluri și dacă se schimbă totul, doar titlurile sau fiecare parte separat. Niciun font nu vine de două ori înainte să le fi venit rândul tuturor.
- **Mereu o cale înapoi:** „Adu înapoi fontul meu” din notă, din meniul pictogramei sau Ctrl+Shift+F îți aduce imediat propriul font. Aceste butoane sunt scrise mereu cu fontul obișnuit, chiar dacă zarul a nimerit hieroglife.
- **Nu stă în cale:** participă doar fonturile care pot scrie limba ta, nu se încarcă nimic de pe internet, iar o schimbare așteaptă cât timp scrii, derulezi sau răspunzi la o întrebare. Idle-ul nu observă nimic din toate astea.
- **Încearcă fonturile cu textul tău:** la „Fonturi”, textul tău de probă poate fi arătat în fiecare rând al listei („Și în listă”), cu mostre gata făcute pentru litere și semne care se confundă, precum 0 și O. Marchează-le pe cele mai bune cu o stea.
- **Pagini proprii:** setările se încheie acum cu „Fonturi” și, sub ele, „Limbi”. Limbile se descarcă și se înlătură chiar acolo, fără altă fereastră, iar dialectele vor primi o listă a lor.

- **Teste:** +44 (`tests/test_font_shuffle.py`, `tests/test_qt_font_dice.py`, `tests/test_qt_languages.py`)

## [3.6.5] – 2026-12-30

### Adăugat – Limbile și fonturile trăiesc doar în folderele lor
- **Pune-l acolo și există:** pune un fișier de limbă în `languages` sau un font în `fonts` și îl poți alege după următoarea pornire. Șterge-l și a dispărut. Nimic altceva nu trebuie schimbat.
- **Lipsa nu este o dramă:** ce este stricat sau nu este acolo este sărit fără o vorbă, doar jurnalul își notează. Dacă lipsește limba aleasă, programul vorbește engleza, altfel orice limbă pe care o găsește; dacă lipsește fontul, îl ia pe cel standard. Pornește chiar și când ambele foldere sunt goale.
- **Fiecare fișier vorbește pentru sine:** un fișier de limbă își spune singur numele, direcția de scriere și formatul numerelor. Lista centrală a dispărut, așa că un fișier nu le mai poate pune piedică celorlalte.
- **Fișierele tale rămân:** Setup-ul, actualizările și descărcarea le lasă în pace. Dacă ai schimbat un fișier de limbă al programului, versiunea ta este păstrată în folderul de date înainte ca o actualizare să îl înlocuiască.
- **Direct la folder:** „Gestionează limbile” are noul buton „Deschide folderul”. Limbile sunt acum în ordine alfabetică, cu engleza prima.

- **Teste:** +19 (`tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_portable_builds.py`, `tests/test_qt_languages.py`)

## [3.6.4] – 2026-12-30

### Adăugat – Extensie de browser: valori de piață pe paginile Steam
- **Cât valorează lucrurile:** în căutarea de pe piață și în inventarul tău, un mic semn pe fiecare obiect arată cât ai primi pe el după taxe și câte ai. Valorile vin din ce știe deja programul, așa că o pagină întreagă nu costă Steam nicio întrebare. „≈” marchează o valoare aproximativă din lista întregii piețe.
- **Obiectul a cărui pagină este deschisă:** prețul, cât primești după taxe, câte ai, schimbarea pe 30 de zile și pe un an, intervalul din ultimul an și vânzările din ultimele 24 de ore.
- **Inventarul tău:** pagina inventarului arată câte obiecte ai și cât aduc după taxe.
- **Insigne:** pe pagina unei insigne, un clic află cât costă cartonașele lipsă pentru nivelul următor și pentru cel mai înalt. Butonul următor deschide pagina de cumpărare Steam cu acele cartonașe.
- **Doar privește:** extensia nu cumpără, nu vinde și nu confirmă niciodată nimic, asta faci tu pe Steam. Fiecare parte poate fi oprită, iar tu alegi ce sumă arată semnele și de la ce sumă încolo apar.

- **Teste:** +14 (`tests/test_market_lookup.py`, `tests/test_browser_link.py`)

## [3.6.3] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +11 (`tests/test_qt_rtl.py`, `tests/test_language_complete.py`, `tests/test_combo_installer.py`, `tests/test_desktop_setups.py`, `tests/test_roadmap.py`)

## [3.6.2] – 2026-12-30

### Reparat – Limbile rămân, modurile de pe unități scoase nu se pierd, programele pornesc sigur
- **Un fișier de limbă stricat se dă la o parte:** programul îl ia atunci pe următorul bun în loc să arate goluri. O descărcare eșuată nu le mai ține pe loc pe celelalte, o eroare este anunțată o dată și nu iar și iar, iar înlăturarea limbii de pe ecran nu mai prăbușește fereastra.
- **„Programe pentru jocurile tale” nu se mai împotmolește:** un program care nu vrea să pornească nu le mai oprește pe celelalte, iar unul care tocmai se închide pornește din nou pentru jocul următor. Un istoric golit rămâne golit. Pe Linux pornesc și scurtăturile, și scripturile simple.
- **O unitate scoasă nu este o dispariție:** „Moduri din Atelier” nu mai anunță că ți-au dispărut modurile doar pentru că lipsește o unitate. Un mod care nu încape sau nu poate fi citit nu mai oprește copierea celorlalte.
- **„Fonturi” nu uită nimic:** fonturile cu apostrof în nume funcționează, un font de pe o unitate scoasă rămâne ales, iar un disc plin nu te mai costă lista fonturilor încărcate.
- **Un fișier folosit este doar folosit:** dacă „Mormanul rușinii”, „Jurnal de joc”, „Descărcări Steam” sau istoricul jocurilor nu își pot citi fișierul pentru o clipă, nu mai pun în locul lui o copie mai veche. Pe Windows, fereastra așteaptă mai rar cât timp se salvează ceva.

- **Teste:** +35 (`tests/test_companions.py`, `tests/test_diary.py`, `tests/test_downloads.py`, `tests/test_fonts.py`, `tests/test_language_store.py`, `tests/test_mods.py`, `tests/test_pile.py`, `tests/test_play_history.py`, `tests/test_qt_companions.py`, `tests/test_qt_fonts.py`, `tests/test_window_never_queues.py`)

## [3.6.1] – 2026-12-30

### Adăugat – Alege-ți fontul: 60 incluse, peste 1.800 în plus la cerere
- **Fiecare parte cu fontul ei:** la „Stil” → „Fonturi” alegi cu ce sunt scrise textul, titlurile, listele și codul. Fereastra se schimbă imediat, iar un clic aduce înapoi fontul obișnuit.
- **O listă care se descurcă cu mii:** fiecare nume este scris cu propriul font, chiar înainte să îl încarci. Caută și filtrează după fel, origine și scriere și încearcă propria ta propoziție la orice mărime.
- **Încarcă doar ce îți place:** 60 de familii vin cu programul. Peste 1.800 gratuite de la Google Fonts pot fi încărcate una câte una cu „Încarcă”, mereu verificate și cu licența lor.
- **Colecția ta:** cu „Foldere proprii” îi arăți programului folderele tale de fonturi. Sunt doar citite, nimic din ele nu este schimbat sau copiat.
- **Fără căsuțe goale:** ce nu poate scrie un font, cum ar fi araba, hindi sau japoneza, este scris de altul potrivit. Pentru 19 scrieri vin și mici fonturi Noto, în caz că sistemul tău nu are niciunul.

- **Teste:** +27 (`tests/test_fonts.py`, `tests/test_qt_fonts.py`)

## [3.6.0] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +27 (`tests/test_language_store.py`, `tests/test_qt_languages.py`, `tests/test_desktop_setups.py`, `tests/test_combo_installer.py`)

## [3.5.9] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +57 (`tests/test_mods.py`, `tests/test_qt_mods.py`)

## [3.5.8] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +55 (`tests/test_companions.py`, `tests/test_qt_companions.py`)

## [3.5.7] – 2026-12-30

### Reparat – Notițele nu sunt suprascrise niciodată și niciun launcher nu își pierde jocurile
- **Nimeni nu îți suprascrie notița:** înainte să salveze, „Notițe despre jocuri” se uită ce este între timp în fișier. Dacă alt PC sau telefonul tău a schimbat notița, programul o spune, iar textul tău rămâne în fereastră.
- **Închis înseamnă salvat:** fereastra unei notițe se închide abia după ce notița este păstrată cu adevărat. Un fișier folosit pentru o clipă sau alt cont Steam nu te mai costă textul, iar acesta nu ajunge niciodată la contul greșit.
- **Mementourile numără corect:** modul de repaus și un ceas schimbat nu mai strică timpul de joc, iar o notiță rescrisă este arătată din nou.
- **Un fișier stricat nu oprește pe nimeni:** dacă un launcher are un fișier care nu poate fi citit, „Jocuri din alte magazine” arată totuși tot din celelalte fișiere ale lui și păstrează restul de data trecută. Până acum puteau lipsi toate jocurile acelui launcher.
- **Doar noutățile sunt noutăți:** un launcher citit pentru prima dată, un alt mod de comparare sau un al doilea PC cu același folder nu mai aduc mesaje despre jocuri pe care le ai de ani de zile.
- **Ascuns rămâne ascuns:** un joc ascuns nu mai apare la „Jocuri din alte magazine” când vine doar din biblioteca familiei sau când biblioteca ta încă se încarcă. Orele sunt arătate cu o zecimală, așa că o jumătate de oră nu mai este „0 h”.

- **Teste:** +24 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`, `tests/test_remote_relay.py`, `tests/test_other_shops.py`)

## [3.5.6] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +30 (`tests/test_other_shops.py`, `tests/test_qt_shops.py`)

## [3.5.5] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +34 (`tests/test_jotter.py`, `tests/test_qt_jotter.py`)

## [3.5.4] – 2026-12-30

### Reparat – Steam Cloud este copiat cu adevărat, iar numerele de jucători știu ce este obișnuit
- **Copiile vin cu adevărat singure:** cine deschidea „Salvări în Steam Cloud” la fiecare câteva zile tot amâna copierea automată. Iar după o eroare, o oprire sau închiderea programului, ea continuă acum după câteva ore sau la următoarea pornire, nu abia peste zile.
- **O pagină stricată nu oprește pe nimeni:** dacă Steam nu poate arăta fișierele unui joc, toate celelalte sunt copiate totuși. Iar dacă Steam își reconstruiește pagina, programul nu mai susține că are o copie completă.
- **Două conturi, două foldere:** dacă două conturi de pe același PC au același joc, fiecare primește un folder propriu. Până acum, unul putea împinge salvările celuilalt afară din versiunile mai vechi.
- **Nume ciudate, foldere adânci:** fișierele cu diacritice sau spații în adresă ajung, la fel și căile foarte lungi pe Windows.
- **Fără așteptare nesfârșită:** o unitate de rețea care nu răspunde niciodată nu mai ține PC-ul pornit. Iar un joc deschis cât timp Steam este încă întrebat își arată acum fișierele în locul unei liste goale.
- **„Număr de jucători” învață chiar și când se uită rar:** cu o verificare la fiecare cinci zile sau mai rar, numărul obișnuit nu era cunoscut niciodată. Jocurile fără răspuns nu le mai țin pe loc pe toate celelalte, iar un joc care se trezește de la zero stă în capul listei.
- **Oprit înseamnă oprit:** dacă oprești „Număr de jucători” în timpul unei verificări, aceasta se încheie imediat. Bibliotecile mari nu mai blochează fereastra la salvare și nu se pierde nimic când ieși.

- **Teste:** +24 (`tests/test_players.py`, `tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.3] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +47 (`tests/test_cloud.py`, `tests/test_qt_cloud.py`)

## [3.5.2] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +38 (`tests/test_players.py`, `tests/test_qt_players.py`)

## [3.5.1] – 2026-12-30

### Reparat – Opțiunile de lansare rămân întregi, parolele rămân ascunse și niciun DLC nu este omis
- **Parolele rămân pe PC:** „Opțiuni de lansare” le ascunde acum pentru telefon și când stau între ghilimele simple, după un punct și virgulă sau într-o adresă web.
- **Adăugarea pune doar ce lipsește:** un șablon cu `-novid -nojoy` nu mai pune `-novid` de două ori. Variabilele precum `PROTON_LOG=1` rămân chiar în față, altfel jocul nu ar fi pornit.
- **Nimic nu este șters din greșeală:** dacă editezi mai multe jocuri cu opțiuni de lansare diferite și apeși OK pe rândul gol, toate rămân cum sunt. Scoaterea unei opțiuni nu mai atinge jocurile care nu au avut-o niciodată.
- **Gata imediat:** opțiunile de lansare se deschid și înainte să fie încărcată biblioteca ta. Ce schimbi chiar în Steam este observat și cât timp mai așteaptă altă schimbare.
- **„DLC-urile jocurilor tale” pe un server:** fără fereastră, pagina spunea mereu că nu există conexiune cu Steam. Acum îți arată DLC-urile și acolo.
- **Fiecare DLC contează:** jocurile cu peste 500 de DLC-uri erau tăiate, Train Simulator are aproape 900. Iar la mii de reduceri fereastra nu mai stă pe loc secunde întregi.
- **Fără alarmă falsă:** dacă schimbi țara magazinului, nu mai este anunțat fiecare DLC ca reducere nouă. O opțiune schimbată în timpul unei verificări nu mai este uitată.

- **Teste:** +13 (`tests/test_addons.py`, `tests/test_gone.py`, `tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.5.0] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +40 (`tests/test_launch.py`, `tests/test_qt_launch.py`)

## [3.4.9] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +34 (`tests/test_addons.py`, `tests/test_qt_addons.py`)

## [3.4.8] – 2026-12-30

### Reparat – Idle-ul revine mereu după o descărcare, iar „Oprește totul” ajunge la fiecare întrebare către Steam
- **Datul la o parte se încheie mereu:** dacă un folder Steam nu mai răspundea, de exemplu o unitate de rețea oprită, idle-ul putea rămâne pe pauză pentru totdeauna. Acum contează mereu timpul maxim pe care îl setezi.
- **„Descărcări Steam” scapă mai puține:** o actualizare mică, începută și terminată între două verificări, apare acum în listă. Jocurile pe care le ignori contează totuși când programul verifică dacă Steam este ocupat, iar un ceas dat înapoi nu mai încurcă viteza.
- **Opțiunile au efect imediat:** oprirea supravegherii încheie și datul la o parte și nu mai ține PC-ul treaz. Cât timp se păstrează lista se aplică pe loc, iar „Verifică acum” își arată rezultatul chiar și cu supravegherea oprită.
- **„Oprește totul” ajunge peste tot:** oprește acum și întrebările pentru „Nu mai sunt de vânzare”. Schimbarea altei opțiuni nu le mai pornește din nou pe cele pentru nivelul tău Steam. Cât timp schimbi contul sau ești offline, magazinul este lăsat în pace.
- **„Nu mai sunt de vânzare” întreabă mai puțin:** dacă magazinul omite un joc din răspuns, este întrebat din nou cel mai devreme după o oră, nu la fiecare 30 de secunde. Un magazin care știe doar câteva dintre jocurile tale nu mai este luat drept unul schimbat.
- **Notițele rămân:** dacă un joc lipsește pentru scurt timp din biblioteca ta, ziua în care a dispărut din magazin se păstrează 90 de zile.

- **Teste:** +18 (`tests/test_downloads.py`, `tests/test_gone.py`, `tests/test_steam_level.py`, `tests/test_qt_stop_all.py`)

## [3.4.7] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +27 (`tests/test_gone.py`, `tests/test_qt_gone.py`)

## [3.4.6] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +50 (`tests/test_downloads.py`, `tests/test_qt_downloads.py`)

## [3.4.5] – 2026-12-30

### Reparat – „Vitrină cu trofee” se umple și fără modul realizări, iar „Mormanul rușinii” îți știe ritmul adevărat
- **„Vitrină cu trofee” nu mai rămâne goală:** știa doar jocurile ale căror realizări fuseseră numărate înainte de modul realizări. Acum întreabă despre fiecare joc, iar despre jocurile jucate de curând întreabă la fiecare verificare.
- **Și prima contează:** prima realizare a unui joc și tot ce vine într-un joc abia început apar acum la cele mai noi și în mesaje. Înainte apăreau doar jocurile care aveau deja una.
- **Mai puține alarme false:** un singur joc despre care Steam nu spune nimic nu îți mai face profilul să pară privat. O bibliotecă goală nu mai golește vitrina, iar un joc cu cincizeci de realizări la 0,0 % nu și le mai ascunde pe celelalte.
- **„Oprește totul” rămâne:** schimbarea unei opțiuni nu mai pornește din nou întrebările către Steam. Ce s-a citit înainte de oprire este totuși anunțat.
- **„Mormanul rușinii” ține conturile separate:** dacă schimbi SteamID-ul în timp ce lista este citită, orele unui cont nu mai ajung în notițele celuilalt.
- **Un ritm mai adevărat:** ce ai jucat pe un Steam Deck sau pe alt PC contează acum pentru „Mormanul rușinii”. Jocurile incluse de curând își primesc timpul de parcurgere imediat, iar un timp scris de tine cât timp lista este citită nu se mai pierde.

- **Teste:** +20 (`tests/test_trophies.py`, `tests/test_pile.py`)

## [3.4.4] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +41 (`tests/test_pile.py`, `tests/test_qt_pile.py`)

## [3.4.3] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +28 (`tests/test_trophies.py`, `tests/test_qt_trophies.py`)

## [3.4.2] – 2026-12-30

### Reparat – „Fă loc” și „Jurnal de joc” spun același lucru și nimic nu pleacă fără o întrebare
- **Aceleași ore reale peste tot:** „Fă loc”, „Jurnal de joc” și „Ce joc astăzi?” scad acum idle-ul în același fel. Un joc ținut în idle după încărcarea bibliotecii avea înainte prea puține ore reale sau părea că tocmai a fost jucat.
- **Întâi jucat, apoi în idle:** Steam păstrează doar ultima dată. „Fă loc” întreabă acum jurnalul când ai jucat cu adevărat, așa că un asemenea joc nu mai este propus ca neatins.
- **Întâi mereu o întrebare:** ambele liste de jocuri instalate întreabă acum înainte să trimită ceva la Steam, chiar dacă există o copie. O copie incompletă a salvărilor nu mai este socotită copie. Steam întreabă și el după aceea.
- **„Oprește totul” rămâne:** o pagină deschisă pe telefon nu mai pornește imediat citirea din nou. O listă mai veche de zece minute este citită din nou când te uiți la ea, iar o bibliotecă pe care Steam o știe sub două nume contează o singură dată.
- **Jurnalul** îți găsește contul chiar dacă devine cunoscut abia mai târziu, renunță imediat la sesiunile prea vechi și se umple de îndată ce biblioteca este încărcată.
- **Telefoane:** un telefon care nu are voie să vadă o pagină nu îi mai poate apăsa nici butoanele. Asta este valabil pentru „Fă loc”, „Jurnal de joc”, salvări, capturi de ecran, nivelul Steam, verificarea Steam, prețuri și lista de dorințe.

- **Teste:** +22 (`tests/test_real_hours_v342.py`, `tests/test_room.py`, `tests/test_diary.py`, `tests/test_qt_room.py`, `tests/test_phone_parity.py`)

## [3.4.1] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +38 (`tests/test_diary.py`, `tests/test_qt_diary.py`)

## [3.4.0] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +29 (`tests/test_room.py`, `tests/test_qt_room.py`)

## [3.3.9] – 2026-12-30

### Reparat – Copii mai sigure ale capturilor de ecran și o verificare Steam mai blândă
- **Nimic nu este înlocuit vreodată:** o copie este scrisă lângă locul ei, comparată cu originalul și abia apoi își primește numele. Dacă alt program pune acolo în aceeași clipă un fișier cu același nume, rămân amândouă.
- **O imagine rea nu oprește nimic:** o captură care nu poate fi citită sau un joc al cărui folder refuză fișiere nu mai ține pe loc imaginile celorlalte jocuri. O unitate plină este acum numită ca motiv.
- **Folderul:** „Copiază din nou ce lipsește” se asigură întâi că folderul este accesibil, înainte să uite ceva. Un folder din interiorul celui al lui Steam este recunoscut și când are alt nume, de exemplu printr-o legătură.
- **Verificarea Steam întreabă cu blândețe:** între oricare două cereri este o pauză. Dacă Steam spune că este prea mult, acea adresă este lăsată în pace 15 minute, chiar dacă pornești o verificare manual.
- **A doua privire** întreabă doar ce era îndoielnic, nu tot de la capăt. O întrebare oprită la jumătate nu mai este socotită „Steam a schimbat ceva”.
- **„Oprește totul”** ține verificarea Steam oprită chiar dacă îi schimbi imediat după aceea una dintre opțiuni.

- **Teste:** +20 (`tests/test_shot_guard.py`, `tests/test_steam_check.py`)

## [3.3.8] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +32 (`tests/test_shot_guard.py`, `tests/test_qt_shot_guard.py`)

## [3.3.7] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +41 (`tests/test_steam_check.py`, `tests/test_qt_steam_check.py`)

## [3.3.6] – 2026-12-30

### Reparat – Salvări care rămân în siguranță
- **Verificat înainte să conteze:** fiecare copie terminată este recitită înainte să fie păstrată. Una goală sau stricată nu mai trece drept copie, iar fișierele care nu au putut fi citite sunt numite.
- **Restaurarea este totul sau nimic:** copia este verificată întâi, iar salvările tale sunt înlocuite abia când fiecare fișier este gata. Un disc plin nu te mai lasă cu o jumătate de salvare.
- **Curățenia:** copia tocmai făcută rămâne mereu, copiile incomplete nu le mai împing afară pe cele complete, iar două conturi Steam de pe același PC nu și le mai împing afară unul altuia.
- **Oprirea și mutarea:** PC-ul adoarme sau se închide abia după ce jocul pe care tocmai l-ai jucat este copiat, iar cât timp folderul de copii este pe drum spre alt loc, copiile noi așteaptă.
- **„Oprește totul”** încheie acum și o copiere pornită manual de tine, după jocul la care a ajuns. O verificare oprită a nivelului tău Steam nu mai pornește din nou peste o jumătate de minut.
- **Prețuri dorite:** jocurile dăruite sunt anunțate, o dorință pusă înaintea primului preț își păstrează valoarea, iar după o schimbare de țară afli din nou de oferte. Listele de dorințe lungi primesc cel mai mic preț pentru fiecare joc.
- **Nivel Steam:** dacă pe site-ul Steam este conectat alt cont, cartonașele lui nu se mai amestecă cu nivelul tău.

- **Teste:** +33 (`tests/test_save_safety.py`, `tests/test_save_guard.py`, `tests/test_wish_prices.py`, `tests/test_steam_level.py`)

## [3.3.5] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +31 (`tests/test_steam_level.py`, `tests/test_qt_steam_level.py`)

## [3.3.4] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +25 (`tests/test_save_guard.py`, `tests/test_qt_save_guard.py`)

## [3.3.3] – 2026-12-30

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +32 (`tests/test_wish_prices.py`, `tests/test_qt_wish_prices.py`)

## [3.3.2] – 2026-12-29

### Reparat – Oprit rămâne oprit
- **Paznicul cartonașelor:** jocurile oprite manual sau cu „Oprește totul” se odihnesc acum cu adevărat până vin alte cartonașe. Înainte, paznicul le putea porni din nou imediat.
- **„Oprește totul” și ieșirea** încheie acum și verificarea pentru 100 % pierdut și citirea prețurilor plătite. O verificare întreruptă este recuperată mai târziu în loc să fie socotită făcută, iar mesajul despre un termen de rambursare nu se mai pierde.
- **Schimbarea contului Steam:** prețurile plătite și cartonașele rămase ale unui cont nu mai apar la celălalt, iar starea ta la prieteni este pusă la loc înainte să se închidă Steam.
- **Protecția la rambursare:** dacă paznicul cartonașelor continuă după o schimbare de cont, lasă în continuare în pace jocurile pe care le poți da înapoi.
- **Un mesaj sincer:** dacă paznicul cartonașelor a lăsat jocuri deoparte, nu mai spune că toate cartonașele sunt adunate.

- **Teste:** +12 (`tests/test_card_watch.py`, `tests/test_engine_accounts.py`, `tests/test_paid_prices.py`, `tests/test_perfect_games.py`, `tests/test_friend_status.py`, `tests/test_qt_stop_all.py`)

## [3.3.1] – 2026-12-29

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +20 (`tests/test_card_watch.py`, `tests/test_qt_card_watch.py`)

## [3.3.0] – 2026-12-29

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +32 (`tests/test_paid_prices.py`, `tests/test_qt_paid.py`)

## [3.2.9] – 2026-12-29

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +34 (`tests/test_friend_status.py`)

## [3.2.8] – 2026-12-29

### Reparat – O vânzare nu mai este întreruptă
- **Vânzarea inventarului:** cât timp lucrurile tale sunt puse în vânzare, PC-ul rămâne pornit, actualizările așteaptă, iar ieșirea întreabă întâi. Înainte să schimbi contul Steam, vânzarea este încheiată cum trebuie.
- **Timpul rămas al unei vânzări:** stă pe loc cât timp pui vânzarea pe pauză sau trebuie să confirmi întâi oferte. Înainte tot scădea.
- **Jocurile ascunse rămân în afara mesajelor:** știrile și 100 % pierdut nu le mai numesc, iar numerele de pe butoane se potrivesc cu listele.
- **Realizările prietenilor:** prietenii care își ascund orele sunt citiți din nou în întregime, așa că apar realizările noi. Un răspuns gol de la Steam nu mai este socotit „fără realizări”.
- **Știri:** o postare veche poate fi pusă înapoi ca necitită, chiar și la mii de postări.

- **Teste:** +17 (`tests/test_between_versions.py`)

## [3.2.7] – 2026-12-29

### Reparat – Jurnalul modificărilor arată din nou textele potrivite
- **După trecerea de la un vechi 5.x:** fereastra jurnalului modificărilor arăta textele unor versiuni mai vechi care avuseseră cândva același număr. Programul observă acum singur asemenea rămășițe și încarcă textele potrivite. Nici actualizările automate nu mai rămân oprite din cauza unei note rămase.
- **Indicația „afișat în engleză”** apare acum doar la versiunile în care ceva este cu adevărat în engleză.
- **Buton nou „Șterge și reconstruiește”** sub lista de versiuni: șterge doar textele salvate ale jurnalului modificărilor și le încarcă din nou. Setările și timpii de joc nu sunt atinși, iar fără internet rămân textele vechi.
- **Teste:** +51 (`tests/test_card_buy.py`, `tests/test_changelog.py`, `tests/test_qt_card_buy.py`, `tests/test_release_workflow.py`, `tests/test_version_back.py`)

## [3.2.6] – 2026-12-29

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +54 (`tests/test_friend_achievements.py`, `tests/test_qt_friend_achievements.py`, `tests/test_remote_friend_ach.py`)

## [3.2.4] – 2026-12-29

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +26 (`tests/test_game_news.py`, `tests/test_game_news_desk.py`, `tests/test_qt_news.py`)

## [3.2.3] – 2026-12-29

### Adăugat – Extensie de browser: prețul și cel mai mic preț pe paginile din magazin
- **Prețul și cel mai mic preț:** pe pagina din magazin a unui joc pe care nu îl ai încă, caseta arată prețul de azi, cel mai mic preț din toate timpurile cu ziua lui și cât de departe sunt unul de altul. La cel mai mic preț se face verde. Pentru asta este nevoie de propria ta cheie IsThereAnyDeal gratuită în setările de preț ale programului.
- **Fără cheie:** caseta arată cel mai mic preț pe care l-a văzut chiar programul și de când urmărește. Nu susține că acesta a fost cel mai mic din toate timpurile.
- **Reglabil:** oprește-o în program sau în extensie, arat-o și pentru jocurile pe care le ai și alege cât de aproape de cel mai mic preț se face caseta verde.
- **Monede:** prețurile în zloți, franci, dolari canadieni și multe altele sunt recunoscute acum ca atare, în loc să fie luate drept euro sau dolari americani.
- **Teste:** +11 (`tests/test_price_lookup.py`, `tests/test_browser_link.py`)

## [3.1.9] – 2026-12-29

### Reparat – Planurile de timp de joc nu se mai împotmolesc
- **Blocuri cu „Cum spune lista de redare”:** dacă lista de redare țintea un preț pe oră sau terminarea unui joc, blocul aștepta la nesfârșit și nu pornea nimic. Acum rulează, iar setările arată opțiunile potrivite.
- **O țintă nouă contează pentru fiecare joc:** după ce creșteai orele, schimbai planul sau aruncai din nou zarurile, jocurile care trecuseră deja rămâneau „gata”. Acum merg mai departe până la ținta nouă.
- **Aplicații de telefon mai vechi și linia de comandă:** schimbarea orelor schimbă doar orele. Înainte putea transforma un bloc în alt fel de bloc.
- **Fără fereastră (server):** un plan de pe telefon cu un preț ca țintă își încarcă acum prețurile imediat.
- **Calculator de recuperare:** linkurile Steam care conțin „=” sunt acceptate.

- **Teste:** +7 (`tests/test_plans.py`, `tests/test_remote_settings.py`, `tests/test_chase.py`)

## [3.1.8] – 2026-12-28

### Securitate – Constatări de securitate verificate și goluri închise
- **Foldere (Linux):** o cale relativă din `XDG_CONFIG_HOME` sau `XDG_DATA_HOME` este acum ignorată, cum cere standardul. Înainte, setările și cheia puteau ajunge în orice folder din care era pornit programul.
- **Căi din afară:** folderele din variabilele de sistem, folderul Steam și biblioteca Steam trec acum printr-o singură verificare comună, care acceptă doar căi complete. Datele tale rămân unde sunt.
- **Browserul de conectare (Linux, macOS):** înainte de conectare este închis doar un browser de conectare rămas de la acest program. Înainte putea fi lovit și alt program cu o cale asemănătoare în comandă.
- **AppImage:** linia de comandă se repornește singură doar dintr-un fișier `.AppImage` adevărat.
- **Pluginul pentru Steam Deck:** două goluri raportate într-o unealtă de construire sunt închise. Pluginul însuși este neschimbat.

- **Teste:** +10 (`tests/test_env_paths.py`)

## [3.1.2] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +35 (`tests/test_friend_hours.py`, `tests/test_qt_friends.py`)

## [3.1.1] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +21 (`tests`)

## [3.0.9] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +17 (`tests/test_power_cost.py`)

## [3.0.8] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +31 (`tests`)

## [3.0.7] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +52 (`tests`)

## [3.0.6] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +5 (`tests/test_count_versions.py`)

## [3.0.5] – 2026-12-27

### Adăugat – Liste de aceeași mărime în fiecare mod și doar rânduri întregi
- **O singură mărime:** listele de la Timp de joc, Realizări și Pachete gratuite au acum exact aceeași înălțime, așa că nimic nu sare când comuți. Dacă vrei, asta este valabil pentru toate paginile cu o listă mare.
- **Zoom care se fixează:** fiecare treaptă arată exact un rând mai mult sau mai puțin, iar rândurile umplu lista. Jos nu mai este tăiat niciun rând la jumătate, oricare ar fi mărimea ferestrei.
- **Rând cu rând:** derularea se oprește mereu pe un rând întreg, acum și după ce tragi de bara de derulare. Și sfârșitul unei liste este un rând întreg.
- **Setat într-un singur loc:** *Setări → Stil → Mărimea listelor și rânduri întregi*. Tot acolo alegi un număr fix de rânduri pentru toate modurile, rândurile pe treaptă de zoom și rândurile pe pas de rotiță.
- **Teste:** +8 (`tests/test_list_size.py`)

## [3.0.4] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +14 (`tests/test_card_farming.py`, `tests/test_engine_extras.py`, `tests/test_qt_free.py`)

## [3.0.3] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +35 (`tests`)

## [3.0.2] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +10 (`tests/test_real_games.py`), +4 (`tests/test_qt_boom.py`)

## [3.0.1] – 2026-12-27

### Schimbat – Vânător de ranguri: locuri și ore într-o singură listă, iar cardurile cu cifre sus
- **O listă în loc de două:** locurile următoare și obiectivele în ore stau într-o singură listă, sortată după ore. Fiecare rând arată locul și orele alături. La un obiectiv precum 20.000 h vezi și la ce loc duce (≈ = estimat).
- **Mai ușor de citit de-a latul:** fiecare al doilea rând este umbrit, iar rândul de sub mouse iese în evidență. *Setări → Vânător de ranguri → Umbrește lista locurilor și obiectivelor* oferă rânduri, coloane, ambele sau nimic.
- **Întâi privirea de ansamblu:** cardurile cu titluri, timpul total de joc, valoarea contului și realizările stau acum deasupra vânătorului de ranguri. Asta se poate opri (*Arată cardurile cu cifre deasupra vânătorului de ranguri*).
- **Estimare mai bună:** o urcare rapidă sau lentă nu mai strâmbă locurile apropiate de primele 100, iar fiecare rând folosește ritmul arătat deasupra listei.
- **Teste:** +6 (`tests/test_rank_places.py`, `tests/test_qt_rank.py`)

## [3.0.0] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +11 (`tests`)

## [2.9.8] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +16 (`tests/test_remote_settings.py`), +2 (`tests/test_qt_settings.py`)

## [2.9.7] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +4 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`)

## [2.9.6] – 2026-12-27

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +14 (`tests/test_note_bundle.py`)

## [2.9.5] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +14 (`tests/test_chat_sync.py`), +1 (`tests/test_chat_desk.py`), +1 (`tests/test_qt_chat.py`)

## [2.9.4] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +1 (`tests/test_phones.py`)

## [2.9.2] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +10 (`tests/test_rank_places.py`), +1 (`tests/test_qt_rank.py`)

## [2.9.1] – 2026-12-26

### Adăugat – Asistent de configurare: pas cu pas prin cele mai importante setări
- **La prima pornire** pune câte o singură întrebare, în nouă pași scurți: limba, contul Steam, timpul de joc, stilul, telefonul, AI, imaginile și ce face închiderea ferestrei. Propunerile bune sunt deja alese sau marcate cu „recomandat”.
- **Nimic nu este obligatoriu:** „Sari peste” îl închide oricând, iar totul poate fi schimbat mai târziu în setări. Cine folosește deja programul nu este deranjat. Îl găsești din nou oricând în setări, la „General”.
- **Arabă:** cercurile opțiunilor stau acum în dreapta, iar textul lor nu mai este tăiat.
- **Teste:** +27 (`tests/test_setup_guide.py`, `tests/test_qt_setup_guide.py`)

## [2.9.0] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +1 (`tests/test_release_workflow.py`)

## [2.8.9] – 2026-12-26

### Schimbat – Telecomanda de pe telefon: totul pe o singură pagină clară, cu un singur cod QR
- **Trei pași de sus în jos:** pornește-o, alege unde vrei să folosești telefonul, asociază-l. Telefoanele tale asociate stau chiar dedesubt. Tot ce este rar stă la „Avansat”.
- **„Doar acasă” sau „Acasă și pe drum”:** Cloudflare nu mai este o a doua lume lângă Wi-Fi-ul tău, ci se adaugă peste el. Acasă totul merge mai departe prin Wi-Fi.
- **Un cod QR în loc de două:** pagina îl arată mereu pe cel potrivit alegerii tale. Cu „Acasă și pe drum” îl scanezi o dată, apoi telefonul comută singur între Wi-Fi și cutia poștală.

## [2.8.8] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +2 (`tests/test_phones.py`)

## [2.8.6] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +10 (`tests/test_tripwire.py`)

## [2.8.5] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +24 (`tests/test_net_history.py`)

## [2.8.4] – 2026-12-26

### Schimbat – Vânător de ranguri: numărători inverse simple, un al doilea obiectiv și totalul în zile
- **Numărătoare inversă fără dale:** timpul până la următorul obiectiv este scris acum ca timpul total de joc, pe un singur rând simplu: 3 zile · 21 h · 47 min · 49 s. Toată zona este mai compactă.
- **Două obiective deodată:** lângă următorul obiectiv, o a doua numărătoare inversă merge spre unul îndepărtat, 100.000 de ore dacă nu îl schimbi (*Setări → Vânător de ranguri → Al doilea obiectiv alături, în ore*, 0 = oprit). Într-o fereastră îngustă, cele două stau una sub alta.
- **Totalul în zile:** sub timpul total de joc citești „= 730,4 zile în total”. Este același timp convertit, nimic de adunat. Dacă vrei, este împărțit în zile, ore, minute și secunde sau oprit (*Convertește timpul total de joc în zile, dedesubt*).
- **Teste:** +3 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.8.1] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +34 (`tests/test_release_calendar.py`, `tests/test_release_calendar_window.py`)

## [2.8.0] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +32 (`tests/test_game_dice.py`, `tests/test_qt_dice.py`)

## [2.7.9] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +44 (`tests/test_pc_power.py`)

## [2.7.8] – 2026-12-26

### Adăugat – O extensie de browser care arată pe paginile Steam cât de departe este aici un joc
- **O casetă pe pagina jocului:** în magazin, în comunitate și la cartonașele de schimb vezi orele, ținta, realizările și dacă jocul rulează. Un clic îl pornește sau îl oprește. Dacă este pe lista ta de gratuite, caseta o spune.
- **Semne mici pe imagini:** în căutare, în liste și pe pagina de start, fiecare joc din biblioteca ta își poartă orele. ▶ = rulează, ✓ = țintă atinsă.
- **Pictograma din browser:** arată câte jocuri rulează. Dă clic pe ea ca să le vezi, să oprești unele anume și să pornești sau să oprești timpul de joc.
- **Cum o obții:** Setări → Extensie de browser → „Configurează extensia” arată cei trei pași. Merge în Chrome, Edge, Brave, Opera, Vivaldi și Firefox. Extensia nu este încă în magazinele browserelor, așa că o încarci dintr-un folder; după o actualizare a programului se reînnoiește singură. Firefox o uită când se închide.
- **Privată:** vorbește doar cu programul de pe același PC, cu propria ei cheie. Nu vede nici parole, nici conectarea ta la Steam și nu poate debloca realizări. Dacă vrei, are voie doar să privească.
- **Teste:** +27 (`tests/test_browser_link.py`, `tests/test_browser_extension.py`, `tests/test_qt_browser.py`, `tests/test_release_workflow.py`, `tests/test_changelog_shared.py`)

## [2.7.7] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +9 (`tests/test_remote_review.py`)

## [2.7.6] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +5 (`tests/test_rank_digits.py`)

## [2.7.4] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +8 (`tests/test_log_feed.py`, `tests/test_remote_relay.py`)

## [2.7.3] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +1 (`tests/test_remote_server.py`)

## [2.7.2] – 2026-12-26

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +4 (`tests/test_phones.py`)

## [2.7.1] – 2026-12-25

### Reparat – Setup-ul nu mai renunță din cauza unui program care s-a încheiat deja
- **Rămășițele nu opresc Setup-ul:** uneori Windows ține în lista lui un program încheiat până la următoarea repornire. Setup-ul încerca să îl închidă, nu putea și se oprea fără să schimbe nimic. Acum observă că programul s-a încheiat și merge mai departe.
- **Un eșec arată ca un eșec:** ultima pagină arată acum o cruce, spune „Eșuat” în loc de „Gata”, dă motivul și ce este de făcut.
- **Nume de fișiere mai scurte:** descărcările nu mai au „Python-Tkinter” în nume. Doar cele două fișiere de actualizare îl păstrează, pentru că versiunile mai vechi îl caută. Pagina de lansare le arată fără el.
- **Instalările noi** merg în folderul „Steam Idle Automation”. Cele existente rămân unde sunt.
- **Teste:** +5 (`tests/test_updater.py`, `tests/test_release_workflow.py`, `installer_ui/test/setup_test.dart`), `packaging/ci_live_setup.ps1`

## [2.7.0] – 2026-12-25

### Reparat – O singură intrare în bara de activități și în meniul Start din Windows
- **Fără rămășițe în setările barei de activități:** intrările precum „SteamIdleAutomation.exe.sia-old7” sunt înlăturate. Veneau de la actualizările ferestrei vechi. Intrările altor programe nu sunt atinse.
- **Pictograma rămâne pornită:** dacă ai pornit-o în setările barei de activități și Windows uită asta, programul o pornește din nou. Dacă o oprești, rămâne oprită. Setare nouă: „Ține pictograma pornită în setările barei de activități”.
- **O singură scurtătură, numită „Steam Idle Automation”:** fără „Python/Tkinter” în meniul Start, pe desktop și la „Aplicații instalate”. Copiile instalate se redenumesc singure. Dezinstalezi prin „Aplicații instalate”.
- **Teste:** +16 (`tests/test_tray_places.py`, `tests/test_start_menu.py`, `tests/test_qt_background.py`, `tests/test_app_names.py`)

## [2.6.9] – 2026-12-25

### Reparat – Modul de autodistrugere pe un Mac
- **Memoria Mac-ului s-a întors:** avertismentul roșu și jurnalul arată acum și pe Mac memoria liberă și totală și încărcarea procesorului. Înainte era doar o liniuță, iar limita „Frână de urgență” nu intra niciodată în acțiune.
- **După o prăbușire:** aplicația observă acum și pe Mac dacă a fost repornit tot calculatorul sau s-a prăbușit doar ea.
- **Teste:** +1 (`tests/test_self_destruct.py`)

## [2.6.8] – 2026-12-25

### Adăugat – Steam Replay în retrospectiva anului
- **O a șasea pagină, „Steam Replay”:** Retrospectiva anului arată acum și ce a numărat chiar Steam: ore, jocuri, realizări, zile la rând, ore pe lună și cele mai jucate jocuri, lângă ce a consemnat aplicația.
- **Nimic estimat:** Steam numără de la 1 ianuarie până la 14 decembrie pe toate dispozitivele tale, aplicația doar ce a pornit pe acest PC. Pagina o spune. Dacă Steam nu dă numere, îți zice de ce, iar un buton deschide Replay pe pagina Steam.
- **Notă sinceră:** Citirea a fost testată cu Replay-uri publice adevărate. Un Replay privat are nevoie de conectarea ta la Steam sau de cheia ta Web API; asta a fost testată până acum doar cu un Steam simulat.
- **Teste:** +17 (`tests/test_steam_replay.py`, `tests/test_qt_review.py`)

## [2.6.7] – 2026-12-25

### Reparat – Titluri greșite în setări
- **Numele potrivite s-au întors:** „Telefoane asociate” se numea „Istoric de preț”, iar „Autentificare Steam cu telefonul” se numea „Liste de redare”, fiecare cu explicația greșită. Două părți ale aplicației folosiseră același nume intern pentru texte diferite.
- **Nu se mai poate întâmpla:** un test nou găsește numele interne folosite de două ori.
- **Modul de autodistrugere:** când închizi avertismentul roșu, cheia lui de pornire este aruncată imediat. Până acum ținea până când fereastra se stingea de tot.
- **Teste:** +2 (`tests/test_i18n_consistency.py`)

## [2.6.6] – 2026-12-25

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +31 (`tests/test_self_destruct.py`, `tests/test_qt_boom.py`)

## [2.6.5] – 2026-12-25

### Adăugat – Schimbă cu prietenii cartonașele în plus
- **„Schimburi de cartonașe” în inventar:** Aplicația compară cartonașele tale în plus cu inventarele publice ale prietenilor și listează schimburi unu la unu, mereu din același joc și de același fel. Poți adăuga și alți oameni cu linkul lor de schimb.
- **Doar se uită:** Aplicația nu trimite, nu acceptă și nu confirmă niciodată o ofertă. Arată lista exactă și deschide pagina de schimb Steam în browserul tău; tu alcătuiești oferta, o trimiți și o confirmi. Un mesaj pentru chat este gata de copiat.
- **„Schimbă cartonașe” în setări:** Ce poate primi fiecare dintre voi, câte exemplare rămân, cartonașe înfoliate, insigne terminate, limită de preț, jocuri sărite și pauza dintre două inventare. Într-o fereastră îngustă, inventarul arată acum o listă în loc de file tăiate.
- **Teste:** +35 (`tests/test_card_swap.py`, `tests/test_qt_card_swap.py`)

## [2.6.4] – 2026-12-25

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +27 (`tests/test_giveaways.py`, `tests/test_giveaways_window.py`)

## [2.6.2] – 2026-12-25

### Reparat – Prăbușire rară la deschiderea sau închiderea ferestrei
- **Memoria este curățată la locul potrivit, mereu:** De la 2.2.8, cât timp fereastra este deschisă, doar firul care desenează fereastra curăță memoria. La pornire și la închidere o mai putea face alt fir și putea desface o fereastră care nu era a lui. Acum regula ține de la prima fereastră până la sfârșit.
- **De ce contează la actualizări:** În timp ce versiunea veche se închide, predă ștafeta celei noi. O prăbușire în acea clipă ar fi putut opri predarea.
- **Teste:** +1 (`tests/test_qt_sweep.py`)

## [2.6.1] – 2026-12-25

### Adăugat – O listă de urmărire cu alarmă de preț pentru piața Steam
- **„Listă de urmărire” în inventar:** Pune obiecte pe ea cu clic dreapta, din inventarul tău sau din toată piața, ori prin linkul unei pagini de piață. Pentru fiecare alegi un preț dorit minim și unul maxim, o creștere sau o scădere în procente, intervalul de timp și propriul ritm de verificare.
- **Doar îți spune:** Alarma nu cumpără și nu vinde niciodată nimic și întreabă Steam fără autentificarea ta. Sună o dată, este din nou pregătită când prețul s-a întors și ajunge pe PC și pe telefon. În orele de liniște așteaptă până trec.
- **„Alarmă de preț” în setări:** Cât de des verifică, ce preț contează, câte verificări la rând îi trebuie, mementouri, ore de liniște și pauza dintre două întrebări. La încărcare mare încetinește singură.
- **Teste:** +27 (`tests/test_market_watch.py`)


## [2.6.0] – 2026-12-25

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +35 (`tests/test_outlets.py`, `tests/test_outlets_windows.py`)

## [2.5.9] – 2026-12-25

### Seturi de realizări cu obiective
- **Fila „Seturi”:** Clic dreapta pe un joc → realizări → „Seturi”. Fiecare actualizare, DLC sau clasă pe care Steam o listează ca set primește un rând propriu, cu o bară, ce a mai rămas și ce nu este la îndemână.
- **Un obiectiv pe set:** 50%, un număr simplu sau 0 ca să lași un set în pace. „Deblochează până la obiectiv” deblochează exact atât, implicit întâi pe cele mai obișnuite.
- **Rularea se ține de el:** După ce fiecare set și-a atins obiectivul, jocul este bifat, iar locul lui trece la următorul. Un obiectiv nou îl redeschide.
- **Și manual:** Realizările unui DLC lipsă și cele arhivate sunt marcate cu 🧩 și lăsate deoparte când deblochezi tu însuți, cum făcea deja rularea.
- **Un rezultat sincer:** Programul se uită din nou după salvare și spune câte a omis, a refuzat sau a luat înapoi Steam.
- **Teste:** +27 (`tests/test_ach_sets.py`)

## [2.5.8] – 2026-12-25

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +41 (`tests/test_chat.py`, `tests/test_chat_desk.py`, `tests/test_chat_texts.py`, `tests/test_qt_chat.py`)

## [2.5.7] – 2026-12-25

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +23 (`tests/test_phones.py`)

## [2.5.6] – 2026-12-25

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +12 (`tests/test_qt_late_pages.py`)

## [2.5.5] – 2026-12-25

### Adăugat – Salvări ale jocurilor care nu sunt de la Steam, salvări din registru mai sigure
- **Jocuri din afara Steam:** Fila *Salvări* găsește acum și salvările jocurilor adăugate de tine în Steam și ale jocurilor din folderele pe care le numești. Le caută în baza de date Ludusavi (aproximativ 2.700 de jocuri care nu sunt pe Steam, plus cele care există și în altă parte).
- **Jocuri proprii:** Pentru tot ce nu știe nicio listă, scrie un nume și alege folderele sau fișierele. Copierea și restaurarea merg ca la orice alt joc. Unitățile întregi și folderele precum Documente sunt refuzate.
- **Salvările din registru, restaurate în siguranță:** Înaintea unei restaurări sunt copiate acum și cheile de registru actuale, iar întrebarea le listează. Se scriu doar cheile pe care baza de date le atribuie acestui joc; tot restul dintr-o copie rămâne pe dinafară. Dacă o parte a unei copii este stricată, nu se schimbă absolut nimic.
- **Fără valori pe jumătate:** jocurile Unity păstrează unele numere într-o formă neobișnuită, pe care copiile o tăiau înainte la jumătate. Acum sunt păstrate octet cu octet. Opțiuni noi: și cheile pentru toți utilizatorii, păstrează valorile mai noi sau restaurează exact, limită de mărime. Salvările din registru ale jocurilor care rulează prin Proton pe Linux nu sunt încă acoperite.
- **Teste:** +28 (`tests/test_other_saves.py`), +3 (`tests/test_qt_saves.py`)


## [2.5.4] – 2026-12-25

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +27 (`tests/test_pace_templates.py`)


## [2.5.3] – 2026-12-25

### Reparat – Fereastra stătea pe loc, deși era ocupat doar fundalul
- **Pachete gratuite:** Pagina citea iar și iar lunga listă de pachete a lui Steam chiar în fereastră. Acum asta se întâmplă în fundal și numai când Steam a schimbat lista.
- **Inventar și statistici:** Prețurile după taxe sunt calculate o dată pe preț, nu o dată pe rând. Statisticile sunt numărate pe lângă fereastră.
- **Niciun joc pierdut la o actualizare:** Dacă Windows sau un program de curățenie golise folderul temporar, unele jocuri nu puteau fi predate versiunii noi. Folderul este acum pur și simplu creat din nou.
- **Jurnalul numește vinovatul:** Dacă fereastra nu răspunde mai mult de 1,5 secunde, jurnalul notează și ce altă parte a programului era ocupată.
- **Teste:** +1 (`tests/test_free_dlc.py`), +2 (`tests/test_library.py`), +1 (`tests/test_self_update.py`), +2 (`tests/test_window_never_queues.py`)

## [2.5.1] – 2026-12-25

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +22 (`tests/test_net_watch.py`)

## [2.4.9] – 2026-12-25

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +3 (`tests/test_rank_hunter.py`, `tests/test_remote_details.py`), +1 (`tests/test_qt_rank.py`)

## [2.4.8] – 2026-12-25

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +3 (`tests/test_log_feed.py`)

## [2.4.7] – 2026-12-25

### Reparat – „19 încă neîncărcate”, deși totul era acolo
- **Numărat corect:** Pachetele din fluxul live și DLC-urile gratuite erau în listă, dar nu și în numărul *încărcate*. Așa că pagina cerea pachete pe care niciun clic nu le putea încărca. Acum contează tot ce este în listă, iar ceva lipsește doar cât timp căutarea chiar nu s-a încheiat.
- ***Încarcă TOATE* răspunde:** Cât timp se adăugau pachete sau programul aștepta după Steam, un clic pe el nu arăta nimic. Acum un mesaj scurt spune rezultatul.
- **Teste:** +3 (`tests/test_free_engine.py`)

## [2.4.6] – 2026-12-24

### Nou – Fiecare joc își aduce și DLC-urile gratuite
- **Întâi jocul, DLC-urile imediat după el:** De fiecare dată când este adăugat un joc, programul întreabă Steam care dintre DLC-urile lui sunt gratuite și le pune următoarele la rând. Astfel jocul de bază este deja acolo, iar „are nevoie de jocul de bază” nu li se mai întâmplă.
- **Jocuri pe care le ai deja:** Sunt parcurse în fundal și din nou după 14 zile. Ce se găsește stă în listă cu numărul lui de realizări. Tot ce costă bani este lăsat deoparte.
- **Gratuit, dar numai prin Steam:** Unele DLC-uri gratuite nu au pachet pe web, așa că le poate adăuga doar Steam însuși. Lista le ține la *Sărite*, un clic dreapta le deschide în Steam, iar la cerere programul o face singur.
- **Alegerea ta:** Nouă opțiuni în caseta nouă *DLC-uri gratuite pentru jocurile tale*: care jocuri, ce trece în față, ce se adaugă fără *Pornește*, mesajele și cât de des se caută din nou.
- **Teste:** +26 (`tests/test_free_dlc.py`)

## [2.4.5] – 2026-12-24

### Reparat – Blocat la 244 din 1001: restul ține de un DLC
- **Rularea merge mai departe:** Steam nu deblochează realizările unui DLC care nu este pe contul tău, iar programul bătea totuși la ușa fiecăreia. Acum întreabă întâi Steam, le lasă deoparte, bifează jocul după ce tot restul este gata și îi dă locul următorului. Sunt lăsate deoparte și realizările arhivate de dezvoltator.
- **„DLC-uri lipsă”:** Un buton deasupra listei de realizări arată fiecare asemenea DLC cu jocul lui, numărul de realizări și prețul. Unul gratuit se deschide în Steam cu un clic; programul nu cumpără și nu adaugă niciodată nimic singur.
- **Revine singur:** După ce DLC-ul este pe cont, la 10 minute după ce l-ai deschis în Steam sau după 7 zile, jocul este din nou în lucru. Toate acestea pot fi reglate sau oprite.
- **Fără pauză după un refuz:** Dacă Steam respinge o realizare, programul nu mai așteaptă înaintea următoarei.
- **Teste:** +27 (`tests/test_dlc_sets.py`)

## [2.4.4] – 2026-12-24

### Adăugat – Istoricul de preț al întregii piețe
- **„Istoricul de preț al întregii piețe” (implicit oprit):** Încarcă prețurile pe care le-a avut de la început fiecare dintre cele aproximativ 460.000 de obiecte: întâi propriile tale obiecte, încet și fără autentificarea ta. Asta durează cam șase până la șapte săptămâni de rulare și ocupă aproximativ o jumătate de gigabyte; programul le calculează pe ambele înainte să înceapă. Continuă după fiecare repornire, poate fi pus pe pauză și așteaptă cât timp se încarcă inventarul tău sau lista pieței. Cuprinderea, ordinea, intervalul de timp, ritmul și mărimea sunt opțiuni.
- **„Cât de des se actualizează”:** Propriile obiecte (zilnic) și toată piața (la fiecare 7 zile, înainte 30) au acum fiecare câte un interval, de la zilnic la anual sau doar manual. Înainte ca toată piața să fie încărcată zilnic, programul te avertizează cu numere: aproximativ 14 GB descărcați pe lună.
- **Încărcat o dată, continuat gratis:** După aceea, fiecare actualizare a listei pieței adaugă prețul nou. Vederea pieței are o coloană de 30 de zile, iar un grafic se deschide fără să mai întrebe Steam.
- **Teste:** +26 (`tests/test_market_history.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.3] – 2026-12-24

### Schimbat – Toate setările de cache într-un singur loc
- **Totul la Setări → „Cache și catalogul Steam”:** Opțiunile pentru inventar, istoric, prețuri de piață, pachete de jocuri, ProtonDB, timp de parcurgere, rate de realizări, familie, clasamente, ping-uri și imagini erau împrăștiate pe alte pagini și ferestre. S-au mutat aici, sortate pe teme; toate valorile tale au rămas cum erau.
- **De găsit repede:** Butoanele de sus sar la fiecare temă. „Caută o setare” găsește și istoricul obiectelor tale, iar un rezultat duce direct la locul lui.
- **Istoricul este mai ușor de încărcat:** Lângă opțiunile lui sunt butoane care îl deschid, citesc acum inventarul și încarcă istoricele de preț. Locurile vechi păstrează un buton care duce la setările de cache.
- **Teste:** +2 (`tests/test_qt_settings.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.2] – 2026-12-24

### Reparat – Blocaje în timp ce se încarcă inventarul
- **Gata cu statul pe loc:** La un inventar mare, fereastra se putea opri secunde întregi, iar și iar, cât timp se încărcau prețuri sau istorice de preț. Umplerea listei este acum de aproximativ 14 ori mai rapidă în măsurătoarea noastră cu 1.137 de rânduri și nu se calculează nimic cât timp este deschisă altă pagină.
- **Piața Steam spune de ce așteaptă:** Ia pauză cât timp inventarul tău întreabă Steam, dar arăta doar „Se întreabă Steam ce jocuri au o piață”. Acum spune că așteaptă și că nu se pierde nimic.
- **Direct mai departe după o repornire:** Continuă imediat de la locul salvat, fără să ceară din nou lista jocurilor.
- **Teste:** +2 (`tests/test_inventory.py`), +1 (`tests/test_market_catalog.py`), +1 (`tests/test_qt_inventory.py`)

## [2.4.1] – 2026-12-24

- **Setări mai clare:** „Încarcă din nou totul de la sine” se numește acum „Actualizează automat”, pentru piața Steam și pentru pachete. Actualizarea nu șterge nimic acolo. Și „Obiecte din 1 jocuri” ține de istorie. Cardul pieței spune și ce joc citește: începe chiar cu Steam.
- **Teste:** +10 (`tests/test_app_names.py`), +1 (`tests/test_market_catalog.py`)

## [2.4.0] – 2026-12-24

### Adăugat – Un jurnal de bord pentru inventar
- **Fiecare obiect are un istoric (implicit oprit):** Odată pornit, fiecare citire a inventarului notează cu dată și oră ce este nou, dispărut, mai mult, mai puțin, mai scump sau mai ieftin. Un joc al cărui inventar nu este dat de Steam nu este socotit dispărut. Timpul dinainte de pornire nu poate fi recuperat.
- **„Istoric”:** O vedere nouă listează toate schimbările; „Ce era acolo într-o zi” arată ce aveai în oricare zi și cât valora atunci. Dă clic dreapta pe un obiect și alege „Număr și preț în timp” pentru graficul, lista și exportul lui CSV.
- **Tu alegi cât timp:** 3, 7, 14 sau 30 de zile, 3 sau 6 luni, 1 an, totul sau propriul tău număr de zile; pentru toate obiectele sau pentru unul singur. Un timp mai scurt întreabă înainte să fie șterse intrări mai vechi. Inventarul poate fi citit singur la fiecare 24 de ore, ca să nu scape nicio zi.
- **Graficele** de prețuri și valoare oferă acum și 3, 7 și 14 zile și 6 luni.

### Reparat – O prăbușire rară
- **Căutarea unui blocaj putea provoca o prăbușire:** De la v2.3.9 jurnalul notează unde s-a împotmolit fereastra. Privitul acolo putea ține în viață prea mult o parte a ferestrei desenată pe jumătate, iar programul se putea prăbuși. Acum doar citește din mers.
- **Teste:** +21 (`tests/test_inventory_log.py`), +4 (`tests/test_qt_inventory.py`), +1 (`tests/test_window_never_queues.py`)

## [2.3.9] – 2026-12-24

### Reparat – Fereastra aștepta după cache
- **Jurnalul modificărilor fără pauză:** Era tot timpul în cache, dar ca să se deschidă trebuia să aștepte până când altă parte a programului termina de salvat o listă mare, ceea ce putea dura secunde întregi la scurt timp după o pornire. Acum este citit pe lângă fereastră.
- **Cititul nu mai stă la coadă după salvare:** Asta este valabil pentru fiecare listă din cache, cum ar fi prețurile, pachetele și biblioteca.
- **Jurnalul spune unde s-a împotmolit:** Dacă fereastra nu răspunde mai mult de 1,5 secunde, jurnalul notează ce făcea.
- **Teste:** +6 (`tests/test_window_never_queues.py`)

## [2.3.8] – 2026-12-24

### Adăugat – Inventarul ține minte totul
- **Conținutul și prețurile rămân:** Pagina Inventar se deschide imediat cu ce știa ultima dată, chiar și offline sau fără conectare. Prețurile vechi se fac gri în loc să dispară. Niciodată nu se vinde ceva la un preț vechi; întâi este întrebat din nou Steam.
- **„Istoric de preț”:** Clic dreapta pe un obiect pentru graficul lui cu bucățile vândute, o coloană cu tendința pe 30 de zile și export ca CSV. „Valoarea în timp” arată cât a valorat inventarul tău zi după zi.
- **„Toată piața” (implicit oprit):** Pune în cache aproximativ 460.000 de obiecte cu preț și oferte și le face căutabile. Întreabă încet și fără autentificarea ta, își ține minte locul și poate fi pusă pe pauză. Toate limitele sunt opțiuni.
- **Teste:** +16 (`tests/test_price_history.py`), +22 (`tests/test_market_catalog.py`), +2 (`tests/test_qt_inventory.py`)

## [2.3.7] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +3 (`tests/test_remote_relay.py`, `tests/test_remote_server.py`), +1 (`tests/test_phone_texts.py`)

## [2.3.6] – 2026-12-24

### Reparat – Găsite în jurnalul folosirii de zi cu zi
- **Un fișier folosit nu mai trece drept stricat:** Când un antivirus sau un program de sincronizare ținea o clipă un fișier de setări, programul recurgea la copia de siguranță mai veche. Acum așteaptă puțin și citește fișierul din nou.
- **Jocuri pe care Steam le refuză:** Fără licență pe contul tău, eșuau ca eroare la fiecare rulare. Dacă Steam refuză unul de două ori deși este online, este lăsat acum deoparte o vreme și întrebat din nou mai târziu.
- **Inventar și piață:** Dacă Comunitatea Steam nu îți cunoaște conectarea, pagina inventarului arată acum butonul care te duce la ea. De asemenea, programul nu mai așteaptă iar și iar câte 20 de secunde.
- **Ajutorul pentru evenimente:** După ultimul joc din listă îi lasă lui Steam o clipă ca să adauge obiectul de la reduceri, înainte să se oprească pe ziua aceea.
- **Teste:** +3 (`tests/test_safe_store.py`), +2 (`tests/test_event_helper.py`), +2 (`tests/test_together.py`), +1 (`tests/test_community_login.py`), +1 (`tests/test_licence.py`), +1 (`tests/test_qt_inventory.py`)

## [2.3.5] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +16 (`tests/test_qt_update_seen.py`)

## [2.3.3] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +12 (`tests/test_ping_history.py`)

## [2.3.2] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [2.2.8] – 2026-12-24

### Schimbat – O singură fereastră
- **Fereastra clasică a dispărut:** Era desenată cu Tkinter, care sacada. Cine o folosea primește după actualizare fereastra nouă (Qt), fără să facă nimic; setările și jocurile pornite rămân. Te poți întoarce cu versiunile mai vechi din fereastra de actualizare sau cu lansarea de rămas-bun.
- **Acum și în fereastra nouă:** Un buton pentru cheia IsThereAnyDeal gratuită, „32/32 plin” sus, o indicație când o cheie API are lungimea greșită, un mesaj când salvarea eșuează și mai multe rânduri în jurnal.
- **Prăbușire rară imediat după pornire:** Memoria este curățată acum doar în firul care desenează fereastra, niciodată în mijlocul desenării. Aceasta era cauza cea mai probabilă.
- **Teste:** +5 (`tests/test_farewell.py`), +5 (`tests/test_qt_sweep.py`)

## [2.2.7] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +4 (`tests/test_slot_share.py`)

## [2.2.6] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [2.2.4] – 2026-12-24

### Reparat – Căutarea de pachete
- **Pachetele vechi dispar:** Când catalogul de pachete era complet pentru prima dată, căutarea de pachete putea arăta mai departe pachete învechite. Acum dispar imediat.
- **Teste:** +1 (`tests/test_steam_packages.py`)

## [2.2.3] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [2.2.2] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [2.2.1] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +11 (`tests/test_ach_reach.py`)

## [2.2.0] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +29 (`tests/test_version_back.py`, `tests/test_qt_background.py`)

## [2.1.9] – 2026-12-24

### Reparat
- **Setările din fereastra nouă:** opțiunile de sub un bloc *Avansat* pliat dispăreau odată cu el, de exemplu tabelul de cache. Se văd din nou.

- **Teste:** +30 (`tests/test_steam_packages.py`, `tests/test_steam_packages_ui.py`)

## [2.1.8] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +16 (`tests/test_live_hours.py`, `tests/test_calm_window.py`)

## [2.1.7] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +7 (`tests/test_limit_watch.py`)

## [2.1.6] – 2026-12-24

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +22 (`tests/test_remote_relay.py`, `tests/test_relay_setup.py`, `tests/test_relay_windows.py`)

## [2.1.5] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +30 (`tests/test_folder_merge.py`, `tests/test_folder_connect_tk.py`, `tests/test_qt_settings.py`)

## [2.1.4] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** `tests/test_kept.py`, `tests/test_store_pictures.py`, `tests/test_pictures.py`, `tests/test_cache_manager.py`

## [2.1.3] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +8 (`tests/test_dialog_place_and_counts.py`, `tests/test_changelog.py`, `tests/test_folder_move.py`)

## [2.1.2] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +5 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.1.1] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +26 (`tests/test_bundles.py`, `tests/test_cart.py`, `tests/test_bundles_tab.py`)

## [2.1.0] – 2026-12-23

### Adăugat – Filtrează lista timpului de joc
- **File deasupra listei timpului de joc:** *Toate*, *Rămase*, *Gata* și *Sărite*, fiecare cu numărul ei de jocuri, la fel ca la Realizări și Pachete gratuite. În fereastra clasică și în cea nouă.
- **Mereu live:** un joc care își atinge ținta se mută singur din *Rămase* în *Gata*. Ordinea aleasă rămâne, iar Timp de joc și Realizări își țin minte fiecare propria filă.
- **Teste:** +3 (`tests/test_playtime_tabs.py`)

## [2.0.9] – 2026-12-23

### Adăugat – Iluminarea PC-ului în culorile ferestrei
- **Tastatura, mouse-ul, ventilatoarele și memoria se alătură:** arată aceleași culori în mișcare ca lumina mișcătoare a ferestrei, în același pas cu ea. O cometă lentă alunecă de la o lampă la alta în loc să sară.
- **Două căi, nimic de instalat:** prin OpenRGB, dacă îl folosești deja (pornește acolo „SDK Server”), altfel prin Iluminarea dinamică Windows, care merge doar cât timp fereastra este în față.
- **Vechea iluminare revine:** când o oprești, când programul se închide și, după o prăbușire, la următoarea pornire. Culorile nu sunt scrise niciodată în memoria dispozitivelor.
- **Implicit oprită, cu multe opțiuni:** efect, culori, direcție, viteză, luminozitate, o singură lumină prin toate dispozitivele sau câte o tură întreagă pe fiecare, doar cât timp rulează jocuri și o bifă pentru fiecare dispozitiv. În ambele ferestre.
- Experimental: încă netestat cu dispozitive RGB reale. Fie că merge la tine sau nu, te rog spune-ne într-un issue pe GitHub.
- **Teste:** +24 (`tests/test_rgb_sync.py`, `tests/test_qt_rgb.py`)

## [2.0.8] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +28 (`tests/test_playlists.py`, `tests/test_qt_playlists.py`)

## [2.0.7] – 2026-12-23

### Îmbunătățit – Fereastra nouă merge fluid
- **Designuri și pagini:** un design nou nu mai blochează fereastra. Ce vezi se schimbă imediat, restul urmează. Paginile și meniurile se deschid fără animație lentă, iar grupurile mari de setări se construiesc bucată cu bucată.
- **Lumină mișcătoare:** o cometă lentă alunecă acum uniform în loc să se miște sacadat.
- **Liste:** toate jocurile pornite sunt verzi. Un clic pe un loc gol șterge marcajul, iar marcajul rămâne pe jocul lui când lista se scurtează sau se lungește. Enter deschide jocul marcat, meniul jocului spune când lipsește o licență, iar copierea unui AppID este confirmată.
- **Teste:** +15 (`tests/test_qt_quick.py`)

## [2.0.6] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +17 (`tests/test_apple_connect.py`)

## [2.0.5] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +7 (`tests/test_remote_details.py`)

## [2.0.4] – 2026-12-23

### Îmbunătățit – Întâi fereastra, apoi tot restul
- **Fereastra nu mai atârnă după pornire:** pagina ascunsă de setări era aranjată la fiecare pornire și bloca fereastra cât timp era citită biblioteca. Asta se întâmplă acum când deschizi pagina. Într-un test cu o bibliotecă de 8 secunde, cel mai lung blocaj a scăzut de la 8 secunde la o jumătate de secundă (Linux).
- **Una după alta:** întâi vin jocurile pornite și prezentarea generală. Conectarea la Steam, catalogul Steam și verificarea profilului urmează pe rând. De asemenea, biblioteca nu mai așteaptă până la 20 de secunde după browserul invizibil care reînnoiește conectarea. Poți alege *Totul deodată* și poți seta pauzele la „General” (fereastra nouă) sau la „Extra” (fereastra clasică).
- **Reparat – o pornire chiar înaintea unei actualizări se pierdea:** dacă apăsai Pornește și programul repornea pentru o actualizare cât timp biblioteca era încă citită, versiunea nouă nu știa de asta. Acum pornește rularea. După o actualizare, biblioteca este citită o dată în loc de două ori.
- **Reparat – fereastra închisă se încheie acum cu adevărat:** pe un PC, programul ferestrei clasice rămânea invizibil în urmă după închidere și ținea 2 GB rezervați ore întregi. Acum se încheie imediat după salvare, ca fereastra nouă.
- **Teste:** +19 (`tests/test_start_order.py`, `tests/test_qt_start_order.py`, `tests/test_window_choice.py`)

## [2.0.3] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +22 (`tests/test_phone_login.py`, `tests/test_phone_login_windows.py`)

## [2.0.2] – 2026-12-23

### Îmbunătățit – Un sfert din memorie
- **Mult mai puțin RAM:** cu tot catalogul Steam (317.000 de aplicații) fereastra avea nevoie de 1.393 MB, acum de 331 MB (măsurat pe Linux).
- **Tu alegi:** la „Cache și catalogul Steam” există *Automat*, *Totul în RAM* și *Doar partea activă* (210 MB în același test). *Automat* păstrează totul de la 24 GB de RAM instalat încolo; limita și numărul de aplicații care rămân se pot seta. Cu *Doar partea activă*, o căutare în magazin cu filtre durează câteva secunde.
- **Procese de joc mai ușoare:** micul proces al fiecărui joc nu mai încarcă setările. La 32 de jocuri deodată se adună.
- **Teste:** +18 (`tests/test_catalog_memory.py`, `tests/test_qt_stop_all.py`)

### Reparat
- **Fereastra nouă și modul server:** răspunsul „Da” la încheierea unui mod server pornit nu făcea decât să susțină că s-a încheiat. Acum se încheie cu adevărat.

## [2.0.1] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +16 (`tests/test_rank_ui.py`, `tests/test_qt_rank.py`)

## [2.0.0] – 2026-12-23

### Reparat – Qt
- **Fereastra nouă (Qt) se blochează mult mai rar:** munca din fundal se dă acum la o parte cât timp fereastra desenează.
- **Teste:** +30 (`tests/test_login_pause.py`, `tests/test_give_way.py`, `tests/test_free_engine.py`)

## [1.9.9] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +11 (`tests/test_limit_watch.py`)

## [1.9.8] – 2026-12-23

### Adăugat – Retrospectiva anului
- **Dosarul de personal al PC-ului tău:** butonul *Retrospectiva anului* de pe pagina de statistici deschide un dosar cu cinci pagini: Fișă de pontaj, Ture, Sarcini, Distincții, Recomandare. Fiecare pagină poate fi salvată ca imagine.
- **Doar ce este dovedit:** numără rulările consemnate și timpii de deblocare de la Steam, nu estimează nimic și spune din ce zi încolo există date. La prima pornire citește rulări mai vechi din propriul jurnal al programului. Cu mai multe conturi Steam sare peste asta, pentru că jurnalul nu spune a cui a fost rularea.
- **Șase opțiuni:** de exemplu numărul de jocuri din listă, ascunderea numelor de jocuri sau propoziții simple în loc de cele cu o clipire din ochi.
- **Teste:** +37 (`tests/test_play_history.py`, `tests/test_qt_review.py`, `tests/test_review_open.py`, `tests/test_qt_review_window.py`)

## [1.9.7] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +29 (`tests/test_stop_all.py`, `tests/test_qt_stop_all.py`)

## [1.9.6] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +18 (`tests/test_morning_report.py`, `tests/test_morning_windows.py`, `tests/test_qt_morning.py`)

## [1.9.5] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +26 (`tests/test_rank_hunter.py`, `tests/test_qt_rank.py`)

## [1.9.4] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +17 (`tests/test_tripwire.py`)

## [1.9.3] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +29 (`tests/test_inventory.py`, `tests/test_qt_inventory.py`, `tests/test_inventory_tab.py`)

## [1.9.2] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +38 (`tests/test_steam_deck.py`, `tests/test_remote_server.py`, `tests/test_release_workflow.py`)

## [1.9.1] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +15 (`tests/test_trade_stock.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.9.0] – 2026-12-23

### Reparat – Lista de cache-uri
- Un clic pe *Numele etichetelor* sau *Nume și versiuni din Atelier* din lista de cache-uri arată din nou la ce folosește cache-ul, în loc de nimic.
- **Teste:** +24 (`tests/test_game_facts.py`, `tests/test_collection_rules.py`, `tests/test_qt_store.py`, `tests/test_qt_tools.py`)

## [1.8.9] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +21 (`tests/test_community_login.py`, `tests/test_market.py`, `tests/test_market_window.py`, `tests/test_qt_market.py`)

## [1.8.8] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +30 (`tests/test_phone_push.py`, `tests/test_push_windows.py`, `tests/test_remote_server.py`)

## [1.8.7] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +5 (`tests/test_window_tray.py`, `tests/test_qt_background.py`)

## [1.8.6] – 2026-12-23

### Reparat – Fereastra rămâne pe monitorul ei
- **După o actualizare cu fereastra minimizată:** o fereastră mică se putea deschide după aceea pe monitorul principal. Acum este pusă la locul ei înainte să fie minimizată.
- **Mutată sau ascunsă:** o fereastră maximizată mutată pe alt monitor cu Win + Shift + tasta săgeată se deschide data viitoare acolo, iar o fereastră ascunsă lângă ceas își păstrează ultimul loc.
- **Teste:** +5 (`tests/test_restart_responsive.py`)

## [1.8.5] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +9 (`tests/test_update_auto.py`)

## [1.8.4] – 2026-12-23

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +40 (`tests/test_steam_stream.py`, `tests/test_free_live.py`, `tests/test_free_engine.py`, `tests/test_cache_store.py`, `tests/test_engine_catalog.py`)

## [1.8.3] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +29 (`tests/test_folder_move.py`, `tests/test_qt_settings.py`)

## [1.8.2] – 2026-12-22

### Reparat – Timpul de joc este numărat o singură dată
- **După o oprire sau o pauză:** o rulare nu mai este adunată la ore pe care Steam le-a actualizat deja. Înainte, asemenea jocuri erau luate drept terminate și lăsate deoparte la următoarea pornire, până când programul era repornit.
- **Teste:** +7 (`tests/test_live_hours.py`)

## [1.8.1] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +4 (`tests/test_steam_login.py`, `tests/test_restart_responsive.py`, `tests/test_qt_free.py`)

## [1.8.0] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +9 (`tests/test_free_engine.py`, `tests/test_self_update.py`, `tests/test_update_auto.py`, `tests/test_qt_background.py`, `tests/test_restart_responsive.py`)

## [1.7.9] – 2026-12-22

### Schimbat – O fereastră nouă ordonată, cu zoom
- **Fiecare treabă are propria intrare în meniu:** *Timp de joc*, *Realizări* și *Pachete gratuite* stau acum alături, sortate la *Idle*, *Jocuri* și *Rezultate*. Meniul își arată numele și câte jocuri rulează.
- **O comutare este o comutare:** un clic pe *Realizări* nu mai lasă vechea listă a timpului de joc să stea acolo cât timp programul este ocupat. Căsuțele de căutare stau din nou deasupra coloanelor lor.
- **Zoom:** fă listele mai mari sau mai mici cu butoanele de lângă căutare, Ctrl + rotița mouse-ului sau Ctrl + și Ctrl − (70–250 %). Și toată fereastra poate fi mărită (80–200 %, după o repornire).
- **Setări ca în Windows:** compacte, la mijloc și sortate în cinci zone, în loc să fie întinse pe tot ecranul. Actualizările au propria pagină.
- **Teste:** +10 (`tests/test_qt_smooth.py`, `tests/test_qt_settings.py`)

## [1.7.8] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +6 (`tests/test_store_pictures.py`)

## [1.7.7] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +27 (`tests/test_update_auto.py`, `tests/test_qt_background.py`)

## [1.7.6] – 2026-12-22

### Nou – Numere de rând în fiecare listă de jocuri
- **Numere în extrema stângă:** listele *Timp de joc* și *Realizări* își numără acum rândurile, cum făceau deja Pachetele gratuite: numere simple care arată la ce loc din listă te uiți când derulezi. Încep din nou de la 1 după fiecare ordine, filă sau căutare nouă.
- **Doar un reper:** numerele nu sortează nimic; ordinea vine în continuare din meniu. Un clic pe „#” nu schimbă nimic, iar căsuța de căutare de deasupra lui de la Pachete gratuite, care nu era de niciun folos, a dispărut.
- **Se poate opri:** opțiune nouă în setările ambelor ferestre, salvată ca `row_numbers` în `config.json`.
- **Teste:** +9 (`tests/test_row_numbers.py`, `tests/test_pairing_v365.py`)

## [1.7.5] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

- **Teste:** +13 (`tests/test_licence.py`)

## [1.7.4] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +38 (`tests/test_store_pictures.py`, `tests/test_store_pictures_ui.py`)

## [1.7.3] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +15 (`tests/test_setup_live.py`, `tests/test_desktop_setups.py`, `tests/test_qt_background.py`)

## [1.7.2] – 2026-12-22

### Reparat – Fereastra nouă este fluidă și își arată listele
- **Filtrele își arată din nou jocurile:** *Rămase*, *Gata* și celelalte filtre de la Realizări rămâneau goale la clic. *Pachete gratuite*, administratorul de stocare și piața aveau același cusur. O schimbare durează acum câteva sutimi de secundă.
- **Derularea, reconstruită:** o singură alunecare care urmează rotița imediat și nu durează niciodată mai mult când programul este ocupat. Alunecă și touchpadurile, și rotițele libere. Rândurile sunt desenate o dată și apoi doar mutate.
- **Imaginile sunt acolo înaintea ta:** imaginile salvate ale întregii biblioteci sunt citite în memorie după pornire. Cele lipsă sunt aduse pe tăcute de la Steam.
- **Timp de joc și Realizări comută imediat,** iar un răspuns lent de la Steam după un joc eșuat nu mai ține fereastra pe loc.
- **Reglabil:** senzația alunecării, rândurile desenate, cititul în avans, adusul în avans și memoria pentru imagini (`qt_scroll_style`, `qt_row_cache`, `qt_pic_*` în `config.json`).
- **Teste:** +19 (`tests/test_qt_smooth.py`), +2 (`tests/test_together.py`)

## [1.7.1] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +14 (`tests/test_changelog.py`, `tests/test_qt_background.py`)

## [1.7.0] – 2026-12-22

### Reparat – Ferestre mici
- **Fereastra nouă:** într-o fereastră îngustă, șirurile de butoane continuă pe al doilea rând, panoul de filtre se pliază, iar numele jocurilor rămân de citit în loc să se strângă la trei litere.
- **Fereastra clasică:** rândul de stare de jos și butoanele importului SteamDB erau împinse afară din imagine și se văd din nou. Șirurile de butoane continuă pe al doilea rând, iar filtrele de la *Pachete gratuite* se pliază la un singur rând într-o fereastră joasă (un clic pe titlu le deschide).
- **Linia de comandă și serverul:** setările schimbate de familie și de țintă sunt observate și cât timp biblioteca se încarcă.
- **Teste:** +2 (`tests/test_slot_share.py`), +2 (`tests/test_together.py`), +2 (`tests/test_button_rows.py`), +3 (`tests/test_small_windows.py`), +2 (`tests/test_qt_ui.py`)

## [1.6.9] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +28 (`tests/test_family.py`, `tests/test_qt_family.py`)

## [1.6.8] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +22 (`tests/test_pictures.py`, `tests/test_qt_pictures.py`, `tests/test_remote_server.py`)

## [1.6.6] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +20 (`tests/test_slot_share.py`)

## [1.6.5] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +16 (`tests/test_ach_extras.py`)

## [1.6.4] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +20 (`tests/test_beat_times.py`, `tests/test_qt_tools.py`)

## [1.6.3] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +27 (`tests/test_media_library.py`, `tests/test_qt_media.py`)

## [1.6.2] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +35 (`tests/test_event_helper.py`, `tests/test_event_desk.py`, `tests/test_event_windows.py`)

## [1.6.1] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +24 (`tests/test_market.py`, `tests/test_qt_market.py`, `tests/test_market_window.py`)

## [1.6.0] – 2026-12-22

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +4 (`tests/test_desktop_setups.py`)

## [1.5.9] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +31 (`tests/test_account_switch.py`)

## [1.5.8] – 2026-12-22

### Schimbat – Fereastră nouă (Qt)
- **Fluidă și modernă:** programul se deschide cu o fereastră nouă. Listele se derulează fluid și se opresc pe rânduri întregi, iar ea arată la fel pe Windows, macOS și Linux. S-au mutat toate paginile și toate opțiunile.
- **Designuri și lumină mișcătoare:** designuri gata făcute sau culorile tale și o lumină colorată care aleargă în jurul ferestrei, al cardurilor sau al tabelului. Totul este reglabil și poate fi oprit.
- **Fără overlay grafic:** fereastra desenează fără Direct3D și OpenGL, așa că MSI Afterburner și RivaTuner rămân în afara ei.
- **Fereastra clasică rămâne deocamdată:** *Fereastra clasică* din stânga jos repornește programul cu ea, *Fereastră nouă (Qt)* din setările ei duce înapoi. Jocurile pornite rulează mai departe.
- **Bine de știut:** descărcarea este mai mare, pentru că vine și Qt. Unde fereastra nouă nu se poate deschide (de exemplu pe macOS înainte de 14), se deschide singură cea clasică.
- **Reparat – după o pauză:** când programul luase pauză pentru că jucai tu, era folosit alt dispozitiv sau așa spunea un program orar, jocurile puse pe pauză se încheiau din nou imediat după repornire și cădeau din rulare. Acum merg mai departe.
- **Teste:** +155 (`tests/test_qt_*.py`, `tests/test_window_choice.py`, `tests/test_engine_*.py`, `tests/test_free_engine.py`, `tests/test_eta_text.py`, `tests/test_safe_store.py`)

## [1.5.7] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +27 (`tests/test_game_cheats.py`, `tests/test_macos_workflows.py`)

## [1.5.6] – 2026-12-21

### Reparat – Repornirea după o actualizare
- **Fereastra poate fi folosită imediat:** catalogul magazinului și lista de prețuri sunt citite în fundal. Înainte, programul putea arăta „nu răspunde” aproximativ zece secunde după pornire.
- **Jocurile pornite nu mai sunt arătate ca oprite:** până le preia versiunea nouă, scrie „se preia”. *Pornește* rămâne blocat atâta timp, ca niciun joc să nu ruleze de două ori.
- **Monitorul potrivit:** o fereastră maximizată se deschide pe monitorul pe care era, nu pe cel principal.
- **Teste:** +36 (`tests/test_mcp_plugin.py`, `tests/test_release_workflow.py`, `tests/test_restart_responsive.py`)

## [1.5.5] – 2026-12-21

### Adăugat – Linie de comandă și mod server
- **Scrie în loc să dai clic:** `steam-idle status`, `start`, `stop`, `list`, `log`, `config` și altele controlează programul pornit, cu `--json` și coduri de ieșire pentru scripturi.
- **Mod server:** `steam-idle serve` rulează fără nicio fereastră, cu aceleași setări, programe orare, pauze, telecomandă de pe telefon și acces AI. Așteaptă după Steam, ia pauză când Steam lipsește și se oprește curat.
- **Imagine Docker:** `ghcr.io/rheinwolf/steam-idle-automation:server` cu Steam și o fereastră de browser pentru conectare. Te conectezi tu însuți. Conectarea și idle-ul în container nu sunt încă testate cu un cont adevărat.
- **Reglabil:** grup nou de setări *Linie de comandă și mod server* (`cli_*`, `server_*` în `config.json`). Realizările cer `--yes` de fiecare dată.
- **Teste:** +24 (`tests/test_server_mode.py`)

## [1.5.4] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +20 (`tests/test_unlock_pacing.py`)

## [1.5.3] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +13 (`tests/test_collection_rules.py`)

## [1.5.2] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +28 (`tests/test_other_device.py`)

## [1.5.1] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +37 (`tests/test_changelog_shared.py`, `tests/test_free_filter.py`, `tests/test_macos_workflows.py`, `tests/test_release_workflow.py`)

## [1.5.0] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +12 (`tests/test_mcp.py`, `tests/test_self_update.py`, `tests/test_updater.py`)

## [1.4.8] – 2026-12-21

### Reparat – Rotița mouse-ului derula două ferestre deodată
- **Derulează doar fereastra de sub mouse:** cu fila *Setări* deschisă, rotirea rotiței într-o a doua fereastră (salvări, realizări, liste, orice dialog) derula și pagina de setări din spate. Pagina de setări asculta fiecare mișcare a rotiței din tot programul. Acum derulează numai când mouse-ul este chiar deasupra ei; o căsuță de text sau o listă din pagină care mai poate derula păstrează rotița, iar o listă derulantă sau o căsuță numerică nu mai mișcă pagina în timp ce i se schimbă valoarea.
- **Teste:** +11 (`tests/test_wheel_scope.py`)

## [1.4.7] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +10 (`tests/test_save_browser.py`, `tests/test_savegames.py`)

## [1.4.6] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +8 (`tests/test_cache_central_v389.py`)

## [1.4.4] – 2026-12-21

### Reparat – Fereastra îngheța la „Caută actualizări”
- **Fără îngheț:** când Windows nu lasă programul să scrie în propriul folder (de obicei o instalare pentru toți utilizatorii în Program Files), *Caută actualizări* – și căutarea automată la fiecare 6 ore – îngheța toată fereastra de îndată ce era găsită o versiune nouă. Jocurile în idle mergeau mai departe în fundal până când programul era închis. Cauza era testul de scriere al actualizatorului inclus: Windows răspunde „acces refuzat”, iar funcția Python pentru fișiere temporare citește asta ca „acest nume este ocupat” și încearcă numele următor – de până la aproximativ două miliarde de ori. Testul scrie acum un singur fișier de probă simplu și răspunde imediat.
- **Important pentru 1.3.8–1.4.3:** instalează o dată 1.4.4 cu `…-Windows-Setup.exe` de pe pagina de lansare; fereastra de actualizare a versiunii vechi ar îngheța din nou.
- **Teste:** +4 (`tests/test_self_update.py`)

## [1.4.2] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [1.4.1] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +22 (`tests/test_save_editor.py`)

## [1.4.0] – 2026-12-21

### Adăugat – Programul vorbește 17 limbi
- **15 limbi noi:** franceza, spaniola, italiana, portugheza (Brazilia), neerlandeza, poloneza, rusa, ucraineana, turca, japoneza, chineza (simplificată), chineza (tradițională), coreeana, araba și hindi se alătură englezei și germanei – toate cele aproximativ 1.530 de texte ale programului, cu aceiași substituenți (un test îi verifică pe fiecare).
- **Urmează limba sistemului:** *Setări → Limbă* începe cu *Auto / Sistem* (recomandat). Programul folosește atunci limba de afișare Windows (pe macOS/Linux limba sistemului) și trece la engleză dacă acea limbă nu este una dintre cele 17. Orice limbă poate fi aleasă și manual; `config.json` o păstrează ca `language` (gol = automat). O schimbare are efect după o repornire, iar programul o spune.
- **Numerele și textele Steam se potrivesc:** limbile care scriu 1,5 primesc virgula zecimală, iar paginile Steam și numele realizărilor sunt cerute în limba aleasă (hindi folosește engleza, pentru că Steam nu are hindi).
- Araba este afișată de la stânga la dreapta, pentru că Tkinter nu are o așezare de la dreapta la stânga. Programul Flutter vorbește în continuare engleză și germană.
- **Teste:** +11 (`tests/test_i18n_detect.py`)

## [1.3.9] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +12 (`tests/test_ludusavi.py`)

## [1.3.8] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +18 (`tests/test_schedule.py`)

## [1.3.7] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +18 (`tests/test_stats_editor.py`)

## [1.3.6] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +17 (`tests/test_key_vault_v379.py`, `tests/test_transfer_pack.py`, `tests/test_pairing_v365.py`, `tests/test_credstore.py`, `tests/test_000_key_isolation.py`)

## [1.3.5] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +2 (`tests/test_preview_setup.py`)

## [1.3.4] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +7 (`tests/test_free_all_kinds.py`, `tests/test_cache_store.py`)

## [1.3.3] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +4 (`tests/test_sqlite_vendor.py`, `tests/test_cache_store.py`)

## [1.3.2] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).

## [1.3.1] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +21 (`tests/test_cache_store.py`, `tests/test_cache_manager.py`, `tests/test_catalog.py`)

## [1.3.0] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +1 (`tests/test_release_workflow.py`)

## [1.2.9] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +1 (`tests/test_steamclient.py`)

## [1.2.8] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +3 (`tests/test_catalog.py`)

## [1.2.7] – 2026-12-21

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +2 (`tests/test_steam_login.py`)

## [1.2.6] – 2026-12-20

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +4 (`tests/test_desktop_setups.py`)

## [1.2.5] – 2026-12-20

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +18 (`tests/test_self_update.py`)

## [1.2.4] – 2026-12-20

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +7 (`tests/test_combo_installer.py`, `tests/test_release_workflow.py`, `tests/test_updater.py`)

## [1.2.2] – 2026-12-20

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +19 (`tests/test_pairing_v365.py`)

## [1.2.1] – 2026-12-20

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +3 (`tests/test_changelog_shared.py`)

## [1.2.0] – 2026-12-20

Nicio schimbare proprie – vezi [jurnalul comun al modificărilor](CHANGELOG.md).
- **Teste:** +6 (`tests/test_catalog.py`, `tests/test_ach_potential.py`)

## [1.1.9] – 2026-12-20

### Adăugat – Tot catalogul Steam în cache, cache-urile într-un folder propriu
- **Tot catalogul Steam (opțional, implicit oprit):** *Setări → Pune în cache tot catalogul Steam* încarcă lista de aplicații și numărul de realizări pentru **fiecare aplicație de pe Steam** (cheie Web API + SteamID64) și rulează verificarea profilului Steam („Steam încă adună informații despre acest joc”) pentru fiecare joc cu realizări – întâi propriile tale jocuri. Un joc nou este atunci deja cunoscut când sosește. Salvat, sortat de la 0 la ∞, în `steam_catalog.json`.
- **Actualizează sau refă:** *Actualizează catalogul* întreabă doar despre aplicațiile noi și schimbate (și automat o dată pe zi); *Refă catalogul …* șterge după o întrebare `steam_catalog.json` și `profile_features_cache.json` și începe de la zero. Prima verificare completă a profilului durează aproximativ două zile în fundal (o pagină din magazin la fiecare 2,5 secunde), după aceea se adaugă doar jocurile noi.
- **Pachetele gratuite** refolosesc numerele de realizări din catalog și nu le mai cer de la Steam.
- **Folderul cache:** fiecare cache stă acum într-un folder propriu, separat de setări și progres – implicit `<data folder>\cache`, orice alt folder poate fi ales în setări. Cache-urile existente se mută acolo o dată, nimic nu este suprascris sau încărcat din nou; actualizările aplicației nu le ating niciodată. Ambele programe folosesc același folder (cheia `cache_dir` din `config.json`).
- **Teste:** +6 Python (`tests/test_catalog.py`), +4 Flutter (`test/catalog_test.dart`)

## [1.1.8] – 2026-12-20

### Adăugat – Descărcări native Windows ARM64
- **Windows ARM64:** descărcări noi pentru laptopurile ARM (de exemplu Snapdragon X): `…-Python-Tkinter-windows-arm64-Setup.exe` / `…-windows-arm64-Portable.exe`. Fereastra rulează ca un cod ARM64 nativ, nu în emularea x64 a Windowsului.
- **Partea Steam rămâne x64:** Valve livrează biblioteca Steam (`steam_api64.dll`) doar pentru x64, iar un program ARM64 nu o poate încărca. De aceea, micul proces de pe fiecare joc rămâne x64 și rulează în emularea Windowsului, la fel ca Steam însuși pe laptopurile ARM. Vine în descărcarea ARM64 ca `steam_worker_x64.exe`.
- **Actualizările rămân ARM64:** versiunea ARM64 se actualizează doar la fișiere ARM64, versiunea x64 nu le alege niciodată.
- **Teste:** +6 (`tests/test_worker_launch.py`, `tests/test_updater.py`), CI construiește ambele programe pe un calculator Windows ARM64 adevărat

## [1.1.7] – 2026-12-20

### Schimbat – Fiecare fișier JSON este ușor de citit și sortat
- **Sortat de la A la Z, de la 0 la infinit:** fiecare fișier de date pe care îl scrie programul (setări, liste de jocuri terminate, verificarea profilului Steam, cache-uri din magazin, prețuri …) își listează acum intrările în ordinea citirii: numele alfabetic, AppID-urile după valoare (9 înainte de 10, înainte de 100). Un joc nou verificat este așezat la locul lui în loc să fie adăugat la sfârșit.
- **De citit peste tot:** toate fișierele JSON folosesc acum așezarea lizibilă, cu câte o intrare pe rând; niciunul nu mai este un singur rând nesfârșit. Fișierul-jurnal rămâne cum este.
- **Ordinea care înseamnă ceva rămâne:** listele a căror ordine contează (reguli de colecții, ordinea de căutare, cronologii) o păstrează. Listele de AppID-uri (lista de excluderi, AppID-uri în plus, excepții de la pauză) sunt salvate sortate.
- **La fel în ambele aplicații:** Python și Flutter scriu exact același fișier. Fișierele existente sunt sortate data viitoare când sunt salvate.
- **Teste:** +6 (`tests/test_readable_json.py`), `tests/test_autostart.py` extins

## [1.1.6] – 2026-12-20

### Adăugat – Fiecare lansare are un pachet
- **Pachete pentru fiecare lansare:** fluxul de lucru *Record a deployment* verifică acum și dacă versiunea își are pachetul pe ghcr.io. Dacă lipsește, îl construiește o dată din eticheta acelei versiuni și îl publică. Lipsea doar 0.0.3; fiecare altă lansare avea deja unul.
- **Deployment-uri pentru fiecare lansare:** toate cele 111 lansări, de la 0.0.3 la 1.1.4, sunt consemnate acum ca deployment-uri GitHub care trimit la pagina lor de lansare.
- **Teste:** +1 (`tests/test_release_workflow.py`)

## [1.1.5] – 2026-12-20

### Schimbat – Fișierele .exe pentru Windows nu mai arată ca un malware pentru Microsoft Defender
- **Bootloader propriu:** învățarea automată din Microsoft Defender numea versiunea portabilă v1.1.4 „Trojan” – o alarmă falsă. Cauza este bootloaderul PyInstaller gata făcut (micul despachetator de la începutul fișierului .exe), pe care îl au octet cu octet la fel mii de mostre de malware. Fiecare lansare își compilează acum propriul bootloader din sursă, iar o verificare oprește lansarea dacă se strecoară înapoi cel standard.
- **Detaliile fișierului:** fiecare .exe pentru Windows își numește acum editorul (Rheinwolf), produsul, versiunea și drepturile de autor (clic dreapta → *Proprietăți* → *Detalii*).
- **Întrebări frecvente:** ce este de făcut când Defender sau alt antivirus raportează programul.
- **Teste:** +11 (`tests/test_defender_build.py`)

## [1.1.4] – 2026-12-20

### Adăugat – Foaie de parcurs completă, fiecare lansare devine un deployment
- **Foaia de parcurs din nou completă:** foaia de parcurs din README (în engleză și în toate cele 16 traduceri) listează din nou fiecare versiune lansată, de la 0.0.2 la 1.1.4. Un test nou se asigură că nicio versiune nu poate fi lansată fără rândul ei din foaia de parcurs.
- **Deployment-uri:** fiecare lansare terminată este consemnată acum ca deployment GitHub (mediul *release*) care trimite la pagina ei de lansare – abia după ce sunt încărcate toate fișierele. Versiunile mai vechi pot fi consemnate cu noul flux de lucru *Record a deployment*.
- **Teste:** +6 (`tests/test_roadmap.py`, `tests/test_release_workflow.py`)

## [1.1.3] – 2026-12-20

### Adăugat – Verificarea profilului Steam: explicată în setări + reluare de la capăt
- **Setările arată verificarea:** la *Ca profilul Steam*, un rând live spune cât de departe a ajuns (de exemplu *1.514 din 2.600 de jocuri verificate – rulează, au mai rămas cel mult circa 45 min*; când e gata: câte contează, câte lasă Steam deoparte, câte nu au pagină în magazin), plus o explicație simplă de ce numărul începe ca estimare și devine exact joc cu joc.
- **Reia verificarea …** (întreabă întâi) șterge complet `profile_features_cache.json`, inclusiv copia lui de siguranță, și verifică din nou fiecare joc – pentru când numărul pare greșit sau verificarea s-a oprit cu erori. O verificare care încă rulează se oprește și nu poate scrie la loc fișierul vechi.
- **Reparat – numărul profilului Steam era prea mare:** scurtăturile „peste 100 de realizări” și „cartonașe de schimb Steam” treceau drept „contează pe profil” – greșit la jocurile mai vechi („18+”: 5.000 de realizări, „Deuterium Wars”: cartonașe, ambele lăsate deoparte de Steam). Acum se citește pagina din magazin a fiecărui joc; cache-urile vechi își uită o dată răspunsurile „contează” și le verifică din nou.
- **Teste:** +8 (`tests/test_profile_features.py`)

## [1.1.2] – 2026-12-20

### Adăugat – Rulează mai departe lângă ceas + memoria ferestrei
- **Ce face X-ul:** *Setări → Extra → Butonul X al ferestrei*: întreabă de fiecare dată, rulează mai departe lângă ceas sau ieși. Întrebarea are *Ține minte alegerea mea*.
- **Pictograma de lângă ceas (zona de notificare):** clic stânga = mică prezentare în culorile aplicației (Timp de joc, Realizări, Pachete gratuite cu stare, bară de progres, numere și timp rămas), dublu clic = deschide fereastra, clic dreapta = meniu cu starea, *Deschide fereastra*, pornire/oprire pentru Timp de joc și Realizări și *Ieșire*. Indiciul arată un rezumat pe un rând. Opțional: și butonul de minimizare o ascunde acolo. Vorbește direct cu Windows, fără pachete suplimentare.
- **Memoria ferestrei:** monitorul, poziția, mărimea și starea maximizată/ecran complet (**F11**) revin la următoarea pornire. Dacă acel monitor a dispărut, fereastra se deschide pe monitorul principal, nu în afara ecranului.
- **Pornirea automată *minimizat*** merge lângă ceas când este folosită pictograma.
- **Teste:** +19 (`tests/test_window_tray.py`)

## [1.1.1] – 2026-12-20

### Reparat – *Conectează Claude Desktop* cu versiuni mai noi Claude Desktop
- **Din nou fișierul potrivit:** versiunile mai noi Claude Desktop și-au mutat datele în `%LOCALAPPDATA%\Claude-Data\claude_<id>\`. Butonul scria încă în folderul vechi, unde a rămas doar o notă „mutat”, așa că Claude nu vedea niciodată programul. Acum găsește folderul nou (direct sau prin notă) și scrie acolo; după ce Claude s-a mutat, folderele vechi sunt lăsate în pace.
- **„Conectat” spune adevărul:** o intrare veche dintr-un folder pe care Claude nu îl mai citește nu mai trece drept conectată.
- 🔒 În continuare doar fișiere numite `claude_desktop_config.json`, într-un folder `Claude` sau într-un folder `claude_<id>` aflat direct în `Claude-Data`. Din notă se ia doar numele folderului, niciodată o cale.
- **Teste:** +8 (`tests/test_mcp.py`).

## [1.1.0] – 2026-12-20

### Adăugat – Asistenți AI (MCP)
- **Asistenți AI (MCP):** Programul vorbește **MCP** (Model Context Protocol), standardul deschis pe care îl înțeleg Claude, ChatGPT/Codex, Gemini CLI, Cursor, VS Code, Windsurf, LM Studio și multe altele. O singură interfață pentru orice AI – niciunul nu are nevoie de una a lui.
- *Setări → Asistenți AI (MCP) → Permite asistenți AI.* Dă clic pe **Conectează Claude Desktop** – sau pe **Alte aplicații AI…**, alege-ți aplicația și copiază textul pe care îl arată.
- **Mereu (doar citire):** starea tuturor celor trei moduri cu timpul rămas · căutare în listele mari (mii de jocuri) după nume, stare, progres, ore sau realizări rămase · statistica unei liste · găsește un joc oriunde · jurnalul (cu secretele filtrate) · evenimente (rulare încheiată, țintă atinsă, pachete adăugate) · acest manual în 17 limbi.
- **Doar cu *Permite controlul*:** pornește/oprește Timp de joc, Realizări și Pachete gratuite · reîncarcă biblioteca · jocuri simultane · pornește/oprește un singur joc. Realizările cer în plus un *da* de la tine în chat: AI-ul trebuie să întrebe întâi.
- 🔒 Ascultă **doar pe 127.0.0.1** – nimic din rețeaua ta sau de pe internet nu ajunge la el. Are nevoie de **propria cheie** (nu codul telefonului). 10 chei greșite îl blochează un minut. Nu dă niciodată cheia Steam Web API, cookie-urile de autentificare, codul telefonului sau secretul lui. Rândurile din jurnal sunt filtrate.
- **Teste:** +34 (`tests/test_mcp.py`).

## [1.0.9] – 2026-12-20

### Adăugat – Număr de realizări ca pe profilul Steam
- **Două numere, fiecare se poate porni sau opri:** *Toată biblioteca* adună fiecare realizare din fiecare joc pe care îl ai (ca înainte). *Ca profilul Steam* lasă deoparte jocurile a căror pagină din magazin spune „Steam încă adună informații despre acest joc” – Steam nu le pune la socoteală în numerele de realizări și de jocuri complete ale profilului, de aceea profilul arăta mai puțin. Ambele comutatoare sunt în Setări, lângă deblocarea naturală; *De ce două numere?* explică pe larg.
- **Cum află aplicația:** peste 100 de realizări sau cartonașe de schimb Steam contează mereu; altfel pagina din magazin este citită o dată (o pagină la fiecare 2 secunde, ca Steam să nu blocheze niciodată) și ținută minte în `profile_features_cache.json` (comun ambelor programe).
- **Teste:** 9 teste noi (`test_profile_features.py`), 579 în total.

## [1.0.8] – 2026-12-20

### Adăugat – Țintă combinată: jocurile plătite după preț, tot restul după timp de joc
- **Mod de țintă nou *Combinat*:** jocurile cu preț stau în idle până la ținta lor de preț pe oră (de exemplu 0,00 €/h), iar jocurile gratuite, licențele gratuite, aplicațiile, uneltele și jocurile fără preț până la ținta fixă de timp de joc – ambele într-o singură rulare.
- **Pornire sigură:** cât timp prețurile încă se încarcă nu pornește nimic; la o țintă de timp de joc de 0 stau în idle doar jocurile cu preț.
- **Schimbă ținta în timpul unei rulări:** trecerea între timp de joc fix, nesfârșit, preț pe oră și combinat (sau schimbarea orelor ori a obiectivului €/h) cât timp rulează Timp de joc întreabă acum întâi. După un da, coada este refăcută, iar jocurile pornite al căror timp rămas se schimbă repornesc imediat cu noul timp rămas – timpul deja rulat contează.
- **Teste:** 6 teste noi (`test_price_target.py`, `test_live_retarget.py`), 570 în total.

## [1.0.7] – 2026-12-20

### Adăugat – Timp total estimat pentru toate cele trei moduri
- **O singură oră de final pentru toate:** O bandă nouă *Timp total estimat (toate modurile)* din capul Prezentării generale îți spune cât durează până când Pachetele gratuite au revendicat totul, fiecare realizare este deblocată și fiecare joc și-a atins orele țintă. Modurile merg unul lângă altul, deci nu este suma celor trei estimări, ci clipa în care este gata cel mai lent mod – *cel care încetinește*, numit chiar lângă dată.
- **Paralel, cu intenție:** jocurile revendicate sosesc cu viteza măsurată la Pachete gratuite, un joc cu realizări este întâi deblocat și apoi pus în idle, Realizări și Timp de joc își păstrează propriile limite și împart cele 32 de locuri Steam. Ritmul tău zilnic transformă timpul de rulare într-o dată adevărată. Când nu rulează nimic, arată în avans pașii de la Pachete gratuite pe care i-ai bifat. Ține mouse-ul deasupra pentru calculul pas cu pas.
- **Teste:** 13 teste noi (`test_total_eta.py`, cazuri comune cu programul Flutter), 564 în total.

## [1.0.6] – 2026-12-20

### Schimbat – pagina Setări folosește lățimea ecranelor mari
- **Până la trei coloane:** într-o fereastră lată (de la aproximativ 2100 px, de exemplu un ecran de 32" pe ecran complet) fila Setări își arată grupurile în trei coloane, de la aproximativ 1300 px în două, sub asta într-una singură, ca înainte. Ce grup stă în ce coloană este fix, așa că nimic nu sare de colo colo.
- **Rândurile trec mai jos în loc să fie tăiate:** șirurile de butoane și câmpuri care nu mai încap într-o coloană mai îngustă continuă pe rândul următor, iar textele de ajutor lungi se rup la lățimea coloanei.
- **Teste:** 3 teste noi (`test_settings_layout.py`), 551 în total.

## [1.0.5] – 2026-12-19

### Reparat – „sesiune expirată”, deși erai conectat
- **Fără „sesiune expirată” falsă:** după aproximativ 30 de revendicări în câteva minute, Steam răspundea la următoarele trimițându-le la pagina lui de conectare – deși autentificarea era în regulă (verificarea spunea de fiecare dată *autentificat*). Aplicația lua asta drept o sesiune expirată, o reînnoia iar și iar și cerea în final cookie-uri noi. Acum verifică autentificarea: conectat și totuși trimis la pagina de conectare = limita de activări Steam, deci începe pauza de așteptare normală, iar sesiunea este lăsată în pace.

### Schimbat – Pachetele gratuite doar revendică pachete
- **Fără lanț automat:** *Pornește* de la Pachete gratuite doar revendică acum pachete – cu pauză de așteptare și, dacă este pornită, cu bucla nesfârșită care aduce următoarele pachete după pauză. Comutatoarele *Reîncarcă biblioteca*, *Deblochează realizări* și *Timp de joc în idle* au dispărut: Realizările și Timpul de joc se pornesc în propriile file, iar Pachetele gratuite nu le mai preiau. Setările vechi sunt oprite automat.
- **Teste:** 7 teste noi (`test_login_redirect_limit.py`, `test_claim_only.py`), 548 în total.

## [1.0.4] – 2026-12-19

### Reparat – Fiecare lansare conține exact propria versiune
- **Lansarea construiește commitul potrivit:** fiecare sarcină de construire a unei lansări ia acum exact commitul care a pornit-o. Înainte, o sarcină lua ce arăta `main` în clipa pornirii ei, așa că un pull request integrat în timpul unei construiri putea ajunge sub numărul versiunii dinainte sau o versiune era sărită (așa a rămas v1.0.0 fără descărcări).
- **Teste:** 3 teste noi (`test_release_workflow.py`), 541 în total.

## [1.0.3] – 2026-12-19

### Reparat – pachetele sunt adăugate în ordinea arătată de listă
- **Întâi se ia capul vizibil al listei:** cu *Căutarea în magazin: cele mai noi* și lista sortată după realizări, revendicarea lua cele mai noi titluri (adesea fără număr cunoscut de realizări, deci mult mai jos în listă), iar capul listei nu se mișca niciodată. Acum ia pachetele exact în ordinea arătată de listă: titlul de sus este verificat, adăugat și părăsește lista *Rămase*, apoi urcă următorul.
- **Teste:** 3 teste noi (`test_claim_follows_view.py`), 538 în total.

## [1.0.2] – 2026-12-19

### Reparat – Salvare rezistentă la prăbușiri, ambele programe deodată
- **Fără fișiere pierdute sau scrise pe jumătate:** fiecare fișier de date (setări, jocuri terminate, istoricul pachetelor gratuite, cache-uri, certificatul telecomenzii de pe telefon …) este scris într-un fișier temporar cu nume unic, verificat și abia apoi pus la loc. O prăbușire, o pană de curent sau un disc plin păstrează versiunea dinainte.
- **Reparație automată:** ultima versiune bună rămâne ca `<file>.bak`. Un fișier stricat este refăcut din ea la pornire, cel stricat se păstrează ca `<file>.corrupt`, iar programul îți spune.
- **Python și Flutter în același timp:** salvarea scrie doar setările schimbate de tine și păstrează ce a schimbat între timp celălalt program (la aceeași setare câștigă salvarea de mai târziu); listele de jocuri terminate sunt îmbinate.
- **Salvările eșuate sunt arătate:** un disc plin sau lipsa dreptului de scriere dă acum un mesaj clar, în loc să eșueze pe tăcute.
- **Mai multe secrete ascunse în jurnal:** sunt mascate și tokenul telecomenzii de pe telefon, codul de asociere și cheia IsThereAnyDeal.
- **Lansare doar cu teste verzi:** o lansare este construită abia după ce au trecut toate testele Python și Flutter.
- **Documentație:** introducerea, bannerul și titlurile din README corectate în toate cele 17 limbi; pagina de wiki *Date și confidențialitate* explică salvarea sigură.
- **Teste:** 35 teste noi (salvare sigură, compatibilitatea setărilor cu programul Flutter pe baza unor date de test comune, textele interfeței, AppId-urile Setup-ului), 535 în total.

## [1.0.1] – 2026-12-19

### Schimbat – Design Alpha: lista fișierelor copiate în locul cerculețului
- **Setup-ul Design Alpha – listă live de fișiere:** pe pagina de instalare, Setup-ul Design Alpha arată acum fiecare fișier pe care tocmai l-a copiat, într-o listă care se derulează odată cu el, cu un contor (*123 de fișiere copiate*). Cometa care se învârtea a dispărut. Setup-ul normal este neschimbat.
- **Teste:** testele Setup-ului actualizate, 500 în total.

## [1.0.0] – 2026-12-19

### Reparat – Accesul timpuriu nu era recunoscut, o pauză de așteptare greșită
- **Accesul timpuriu este recunoscut acum:** 0.9.8 încă scria „niciun SubID gratuit” la Idle Medieval Tavern. Motivul: fiecare pagină din magazinul Steam poartă o regulă de stil care pomenește caseta de cumpărare, chiar și când pagina nu are niciuna, iar verificarea o lua drept una. Acum contează doar o casetă de cumpărare adevărată, așa că lista spune *Acces timpuriu fără opțiune de cumpărare – nu se mai vinde jucătorilor noi*. Când `/api/appdetails` nu știe nimic despre o aplicație (jocuri scoase de la vânzare), se citește și pagina din magazin, în loc de „nicio pagină în magazin pentru contul tău”.
- **Teste de joc închise:** Gridiron, NightSpawn și pagini asemănătoare oferă doar *Request access* – lista spune acum *test de joc închis – doar prin „Request access” de pe pagina din magazin*.
- **Steam hotărăște limita, nu contorul nostru:** propriul contor (aproximativ 30 la 90 de minute) doar ghicește limita Steam; adăugările manuale și cealaltă aplicație îl pot face să o ia înainte (arăta 32/30, deși adăugarea manuală încă mergea). Când spune „plin”, următorul pachet este încercat totuși: dacă Steam îl acceptă, de atunci hotărăște Steam, până când anunță el însuși limita; abia atunci începe pauza de așteptare.
- **Teste:** 8 teste noi (`test_store_page_reason_real.py`), 500 în total.

## [0.9.9] – 2026-12-19

### Schimbat – Setup mai deștept, aspect nou opțional
- **Programul pornit este închis întâi:** înainte de instalare, Setup-ul pentru Windows verifică dacă programul rulează din folderul lui de instalare și întreabă dacă să îl închidă. Îl închide întâi cu blândețe (ca un clic pe X, ca idle-ul să se oprească curat) și hotărât dacă încă rulează după 6 secunde. Copiile portabile din alte locuri merg mai departe.
- **Scurtătura de pe desktop la actualizare:** o actualizare arată acum căsuța *Păstrează scurtătura de pe desktop*, bifată dacă scurtătura este pe desktopul tău. Debifeaz-o și scurtătura este înlăturată. Setup-ul combinat face la fel pentru ambele programe.
- **Design Alpha:** un Setup suplimentar `…-Setup-Design-Alpha.exe` cu un aspect întunecat nou (imagine de fundal, pagină de bun venit, apariție treptată, animație la instalare). Instalează exact același program.
- **Teste:** 5 teste noi pentru Setup (`test_combo_installer.py`), 492 în total; proba pentru Windows verifică acum și închiderea și scurtătura.

## [0.9.8] – 2026-12-19

### Schimbat – Un motiv clar pentru fiecare titlu fără licență gratuită
- **Motive clare în loc de „niciun SubID gratuit”:** când o pagină din magazin nu oferă nimic de adăugat, lista spune acum de ce: *costă bani (17,49€, -75%)* la jocurile care sunt doar reduse sau au un weekend gratuit, *Acces timpuriu fără opțiune de cumpărare – nu se mai vinde jucătorilor noi*, *scos de la vânzare*, *încă nelansat (în curând)*, *gratuit de jucat numai prin clientul Steam* sau *nicio opțiune de cumpărare pe pagina din magazin – scos sau nu se vinde în regiunea ta*. Titlurile plătite ajung în grupul *costă bani* și sunt verificate din nou după o săptămână. Intrările sărite înainte își păstrează textul vechi până folosești *Reîncearcă cele sărite*.
- **Teste:** 10 teste noi (`test_no_free_sub_reason.py`), 487 în total.

## [0.9.7] – 2026-12-19

### Reparat – Contoare în timpul căutării, ferestre pe monitorul potrivit
- **Contoare cât timp merge căutarea:** *Încărcate / Total* arată totalul Steam cu un *~* până când este încărcată fiecare pagină (Steam doar îl estimează), iar *rămase* numără doar titlurile deja încărcate – același număr ca fila *Rămase*, de exemplu *10.530 rămase · ~13.104 încă neîncărcate*. Înainte, titlurile încă neîncărcate erau socotite rămase (23.634 în loc de 10.530). Rândul de progres spune *Încărcate: 11.600 / ~24.704*.
- **Ferestrele se deschid pe monitorul potrivit:** ferestrele suplimentare (dialogul Reîncarcă, istoricul, curățarea licențelor …) și casetele de mesaj se deschid centrat peste fereastra programului, pe același monitor. Înainte, Windows le punea în stânga sus pe monitorul principal – cu programul pe ecran complet pe un al doilea monitor, asta arăta ca o prăbușire.
- **Teste:** 8 teste noi (`test_dialog_place_and_counts.py`), 477 în total.

## [0.9.6] – 2026-12-19

### Schimbat – Reîncearcă realizările protejate
- **Butonul de reîncercare s-a mutat:** *Reîncearcă cele protejate* nu mai stă între filele de la Realizări ca o filă în plus. Apare doar în fila *Verificate – protejate*, pus deoparte și fără număr: *🔁 Încearcă din nou ▾* deschide un meniu cu *Toate titlurile protejate (n)*. Un singur titlu se întoarce la *Rămase* cu clic dreapta › *🔁 Reîncearcă acest titlu protejat*.
- **Teste:** 4 teste noi (`test_retry_protected_menu.py`), 469 în total.

## [0.9.5] – 2026-12-19

### Schimbat – Cache-ul Pachetelor gratuite este de citit
- **Fișiere de cache lizibile:** `free_cache.json` (căutarea Pachetelor gratuite) și `appdetails_cache.json` (prețuri, jocuri de bază) sunt salvate acum ca o listă ordonată: indentată, câte o intrare pe rând, în loc de un singur rând nesfârșit. Le poți deschide în orice editor de text și derula în jos. Fișierele existente devin lizibile data viitoare când sunt salvate (orice căutare sau *🔄 Reîncarcă*). Programul citește ambele așezări.
- **Teste:** 3 teste noi (`test_readable_json.py`), 465 în total.

## [0.9.4] – 2026-12-19

### Adăugat – Reîncearcă realizările protejate, o reîncărcare adevărată a Pachetelor gratuite, marcajul rândului
- **Reîncearcă cele protejate:** filele de la Realizări au un buton nou *🔁 Reîncearcă cele protejate (n)*, ca *Reîncearcă cele sărite* de la Pachete gratuite. Trimite fiecare titlu din *Verificate – protejate* înapoi la *Rămase*, iar următoarea rulare de realizări îl verifică din nou după lista actuală Steam. Realizările pe care Steam le marchează ca protejate (doar de pe server) tot nu pot fi deblocate de nicio unealtă – o reîncercare ajută când un joc a fost actualizat sau ceva a eșuat înainte.
- **🔄 Reîncarcă o ia cu adevărat de la zero:** un dialog scurt întreabă ce să golească: cache-ul căutării (listă, total, numere de realizări), cache-ul cu detaliile aplicațiilor (prețuri, jocuri de bază), săriturile automate (costă bani, lipsește jocul de bază, niciun pachet gratuit …) și, dacă vrei, propriile tale sărituri manuale. Alegerea este ținută minte. Titlurile deja adăugate rămân mereu. Contoarele încep de la 0 și cresc din nou cât timp este căutat tot magazinul. *⚡ Încarcă TOATE*, în schimb, păstrează totul și doar continuă de unde s-a oprit ultima căutare.
- **Marcajul rândului dispare:** un clic oriunde în afara unei liste (deasupra ei, pe un buton, în altă listă) sau pe o parte goală a listei înlătură acum rândul marcat. Alegerea unei intrări dintr-un meniu de clic dreapta îl păstrează.
- **Erorile de actualizare sunt arătate din nou:** dacă descărcarea unei actualizări eșua, fereastra arată acum mesajul de eroare Steam Idle Automation în loc să se prăbușească pe tăcute.
- **Teste:** 12 teste noi (`test_retry_protected_reload.py`), 462 în total.

## [0.9.3] – 2026-12-19

### Reparat – Pachete gratuite: jocuri de bază gratuite, jocuri plătite, buton de reîncercare
- **Întâi jocul de bază gratuit:** când un DLC are nevoie de un joc de bază care este și el gratuit (free-to-play sau dăruit cu -100 %), programul adaugă întâi jocul de bază și apoi DLC-ul, în loc să sară definitiv peste DLC. Unele jocuri free-to-play (de exemplu *Simutrans*) pot fi adăugate doar în clientul Steam – atunci DLC-ul o spune, iar clic dreapta › *Adaugă jocul de bază în Steam (client)* deschide fereastra de instalare Steam (închide-o pur și simplu, jocul rămâne în biblioteca ta).
- **Săriturile revin singure:** DLC-urile care așteaptă un joc de bază se întorc la *Rămase* de îndată ce ai jocul de bază.
- **Jocurile plătite nu mai sunt încercate:** căutarea „gratuit” a lui Steam listează și jocuri aflate în weekend gratuit sau în probă (de exemplu *Battlefield 6* la 17,49 €). Acum sunt sărite cu *Costă bani* înainte ca programul să caute măcar o licență.
- **Butonul de reîncercare, reparat:** *Reîncearcă cele sărite ▾* deschide un meniu: toate pachetele sărite (în afară de cele pe care le ai deja și cele sărite manual) sau un singur fel de săritură, fiecare cu numărul lui. Înainte lua înapoi doar pachetele „refuzate”, așa că părea că nu face nimic. Săriturile „Costă bani” sunt verificate din nou după o săptămână.
- **Teste:** 13 teste noi (`test_free_base_and_paid.py`).

## [0.9.2] – 2026-12-19

### Reparat – DLC-uri și moduri fără jocul lor de bază
- **Jocul de bază, recunoscut corect:** acum sunt verificate și modurile comunității (de exemplu *Turok 2: Rok Match*) – datele din magazinul Steam nu numesc pentru ele niciun joc de bază, așa că programul îl citește de pe pagina din magazin. Când serviciul Steam cu detaliile aplicațiilor este ocupat (aproximativ 200 de cereri la 5 minute), este întrebată în schimb pagina din magazin, așa că niciun DLC nu se mai strecoară.
- **Un simplu HTTP 500 nu mai este o „posibilă pauză”:** Steam refuză un DLC fără jocul lui de bază cu un HTTP 500 gol. Programul verifică acum imediat magazinul; dacă lipsește jocul de bază, pachetul este sărit definitiv (*are nevoie de jocul de bază … – Steam a refuzat revendicarea*) și nu se pune la socoteală când este ghicită pauza. Dacă Steam trimite propria propoziție, este arătată cuvânt cu cuvânt.
- **Sărit rămâne sărit:** pachetele salvate ca sărite nu mai apar în capul filei *Rămase* cu o veche etichetă *Eroare* după *Reîncearcă toate cele refuzate*. Revendicarea manuală a unui singur pachet folosește aceleași verificări.
- **Teste:** 13 teste noi (`test_dlc_base_game.py`), 437 în total.

## [0.9.1] – 2026-12-19

### Adăugat – Pornește odată cu PC-ul și continuă după o repornire
- **Pornire automată:** *Setări › Pornește odată cu PC-ul* adaugă o intrare de conectare pentru această ediție (cheia de registru Windows *Run*, folderul de pornire automată Linux, LaunchAgent pe macOS; fără drepturi de administrator). Opțiuni: *apoi continuă idle-ul* (pornit) așteaptă până rulează Steam plus un timp de grație (60 s, reglabil) și repornește Timp de joc și/sau Realizări dacă rulau înainte de repornire; *minimizat* (pornit). Butonul Oprește șterge nota (`resume.json`, comună ambelor ediții); închiderea ferestrei nu o șterge, așa că o pană de curent sau o repornire pentru Windows Update nu mai pune capăt unei rulări idle lungi.
- **Teste:** 13 teste noi (`test_autostart.py`), 424 în total.

## [0.9.0] – 2026-12-19

### Documentație – Wiki complet
- **12 pagini de wiki în 17 limbi:** instalare, primii pași, timp de joc, realizări, Pachete gratuite, unelte suplimentare, telecomanda de pe telefon, referința setărilor (fiecare setare cu valoarea ei implicită), date și confidențialitate, întrebări frecvente și depanare, ghid pentru dezvoltatori.
- **Mereu la zi:** fiecare schimbare la o funcție sau setare actualizează wiki-ul în același pull request; un test nou (`tests/test_wiki.py`) verifică dacă fiecare pagină există în toate limbile și dacă linkurile din wiki funcționează.
- **În programul însuși nu se schimbă nimic.**

## [0.8.9] – 2026-12-19

### Reparat – Pachetele gratuite merg mai departe după o cădere de internet
- **Fără erori false:** când cade internetul, pachetele nu mai sunt marcate ca eșuate („eroare de rețea la pagina din magazin”). Programul observă că Steam nu poate fi contactat deloc, arată „📡 Fără internet 0:12:34” și așteaptă.
- **Continuă singur:** verifică la fiecare 10–60 de secunde și merge mai departe cu același pachet de îndată ce conexiunea s-a întors; jurnalul spune când a plecat și când a revenit. O cădere nu mai este socotită refuz al lui Steam, deci nu poate nici să simuleze o pauză, nici să sară automat peste pachete bune.
- **Căutarea în magazin:** o cădere nu mai consumă încercările căutării – căutarea ia pauză și continuă de unde s-a oprit.
- **Teste:** 10 teste noi (`test_offline_resume.py`), 406 în total.

## [0.8.8] – 2026-12-19

### Documentație – Wiki-ul retras deocamdată
- **A venit prea devreme:** wiki-ul din v0.8.7 este scos din nou pentru moment, ca v0.8.9 să poată veni întâi. Se întoarce complet în v0.9.0.
- **În programul însuși nu se schimbă nimic.**

## [0.8.7] – 2026-12-19

### Documentație – Wiki complet
- **12 pagini de wiki în 17 limbi:** instalare, primii pași, timp de joc, realizări, Pachete gratuite, unelte suplimentare, telecomanda de pe telefon, referința setărilor (fiecare setare cu valoarea ei implicită), date și confidențialitate, întrebări frecvente și depanare, ghid pentru dezvoltatori.
- **Mereu la zi:** fiecare schimbare la o funcție sau setare actualizează wiki-ul în același pull request; un test nou (`tests/test_wiki.py`) verifică dacă fiecare pagină există în toate limbile și dacă linkurile din wiki funcționează.
- **În programul însuși nu se schimbă nimic.**

## [0.8.6] – 2026-12-19

### Documentație – Standarde de comunitate și wiki
- **Fișiere pentru comunitate:** cod de conduită nou, ghid de contribuție, politică de securitate (cum raportezi confidențial o vulnerabilitate), declarație de accesibilitate și pagină de ajutor – toate în 17 limbi.
- **Șabloane GitHub:** formulare pentru rapoarte de erori și propuneri de funcții, un link pentru rapoarte de securitate confidențiale și o listă de verificare pentru pull request-uri.
- **Wiki:** pagină de început, instalare și întrebări frecvente în 17 limbi; paginile stau în `docs/wiki/` și sunt copiate automat în wiki-ul GitHub la fiecare push.
- **În programul însuși nu se schimbă nimic.**

## [0.8.5] – 2026-12-19

### Adăugat – Panou de statistici
- **Pagină nouă de statistici:** titluri, jucate față de niciodată pornite, timpul total de joc, media și mediana pe joc jucat, un grafic cu repartizarea timpului de joc și jocurile tale cele mai jucate. Realizări: deblocate din total, jocuri perfecte, jocuri începute și completarea medie.
- **Valoarea contului ca la SteamDB:** valoarea bibliotecii tale la preț întreg, la prețul actual și la cel mai mic preț din toate timpurile (cheie IsThereAnyDeal), valoarea jocurilor pe care nu le-ai jucat niciodată, prețul tău general pe oră, câte jocuri se rotunjesc deja la 0,00 €/h și două liste: cele mai scumpe ore și jocurile aproape de 0,00 €/h. *Încarcă prețurile* ia prețurile din magazin fără cheie API; prețurile proprii au mereu întâietate.
- **Teste:** 6 teste noi (`test_stats_dashboard.py`), 396 în total.

## [0.8.4] – 2026-12-19

### Securitate – Actualizări și telecomandă de pe telefon mai sigure
- **Actualizări verificate:** actualizatorul inclus descarcă numai de la GitHub prin HTTPS, verifică suma de control SHA-256 pe care GitHub o publică pentru fiecare fișier de lansare și refuză un fișier care nu se potrivește – înainte ca Setup-ul să pornească cu drepturi de administrator. Descărcările ajung acum într-un folder temporar privat proaspăt, iar un nume de fișier nu mai poate arăta în afara lui.
- **Telecomanda de pe telefon:** răspunsurile de eroare nu mai conțin text de eroare intern (putea dezvălui nume de foldere de pe PC), iar lista încercărilor cu cod greșit este limitată, ca multe adrese care ghicesc să nu poată umple memoria.
- **Scanarea codului, verificată:** toate cele 118 constatări ale scanării de cod GitHub (CodeQL) au fost cercetate. Sunt alarme false: căile „necontrolate” vin din propriile tale setări, din variabile de mediu, teste și scripturi de construire, iar programele sunt pornite mereu fără shell. Singura care merita întărită a fost reparată: locul AppImage pe Linux este crezut numai dacă arată cu adevărat spre un fișier `.AppImage`.
- **Teste:** 6 teste noi pentru descărcarea actualizărilor (sumă de control greșită, gazde străine, redirecționări, nume de fișiere nesigure).

## [0.8.3] – 2026-12-19

### Adăugat – Ținta de idle „preț pe oră”
- **Țintă nouă pentru fiecare joc:** în locul unei singure ținte fixe de timp de joc, fiecare joc poate rula până când prețul lui pe oră atinge un obiectiv (Setări › Țintă). Obiectivul implicit 0,00 €: jocul rulează până când prețul ÷ orele se rotunjesc la 0,00 € (sub 0,005 €), de exemplu 0,49 € → 98 h, 1,79 € → 358 h. O limită superioară opțională oprește jocurile scumpe să ceară mii de ore. Jocurile gratuite și cele fără preț sunt lăsate deoparte.
- **Patru surse de preț:** prețul Steam normal (implicit), prețul actual cu reducere, cel mai mic preț Steam din toate timpurile (IsThereAnyDeal, cere propria ta cheie gratuită; fără ea se folosește prețul normal) sau doar prețurile tale proprii. Prețurile din magazin vin fără cheie API și sunt ținute în cache o zi în `prices_cache.json`.
- **Prețuri proprii:** clic dreapta pe un joc › *Setează prețul meu* sau importă un CSV (`AppID;price` sau `name;price`). Un preț propriu are mereu întâietate și este salvat în `own_prices.json`, comun ambelor aplicații. Prezentarea generală arată ținta proprie a fiecărui joc (de exemplu 12,3 / 98).
- **Teste:** 8 teste noi (`test_price_target.py`), 384 în total.

## [0.8.2] – 2026-12-19

### Securitate – Certificate din biblioteci verificate
- **Fără criptografie făcută de noi:** cheia și certificatul telecomenzii de pe telefon sunt făcute acum de pachetul `cryptography` (OpenSSL), nu de propria noastră matematică a curbelor.
- **Pentru tine nu se schimbă nimic:** aceleași fișiere, telefoanele asociate merg mai departe, amprenta se schimbă doar când oricum urmează un certificat nou.
- **La rularea din sursă:** `start.bat` / `start.sh` instalează singure `cryptography` dacă lipsește; fără el telecomanda rulează necriptată și o spune în jurnal.
- **Teste:** testele de certificat rescrise (verificate cu OpenSSL), 376 în total.

## [0.8.1] – 2026-12-19

### Schimbat – Estimări de timp mai deștepte (ETA)
- **Pachetele gratuite în etape:** estimarea împarte acum lista rămasă în revendicări așteptate și sărituri rapide (învățate din rulările tale) și pleacă de la limita adevărată Steam, de aproximativ 30 de licențe la 90 de minute (≈ 20 pe oră), nu de la setarea propriului contor al aplicației. Apoi trece la viteza ta măsurată; zilele recente cântăresc mai mult decât cele vechi.
- **Ritm zilnic:** programul învață la ce ore rulează cu adevărat. Ora de final este acum o dată reală din calendar, nu „dacă PC-ul nu doarme niciodată”.
- **Explicat la trecerea cu mouse-ul:** arată spre un card cu estimare ca să vezi fiecare etapă: pachete rămase, revendicări și sărituri așteptate, viteză măsurată, timp pur de rulare, ritmul tău și un interval realist (de la – până la).
- **Timp de joc și Realizări:** cât timp rulează Pachetele gratuite, cardul arată și cât durează cu tot cu jocurile care încă sosesc. Realizările învață timpul de pornire și secundele pe realizare din jocurile terminate (un mic model liniar – un singur neuron artificial).
- **Fișier comun de învățare:** ambele programe citesc și scriu acum același `eta_stats.json` (versiunea 2) și își păstrează reciproc datele.
- **Teste:** 5 teste noi, 376 în total.

## [0.8.0] – 2026-12-19

### Adăugat – Ordine opțională în bibliotecă, curățare mai deșteaptă a licențelor gratuite
- **Fă ordine în colecții (opțional):** un buton nou din Setări construiește colecții Steam suplimentare din regulile pe care le bifezi: genul principal din magazin, timpul de joc (niciodată / sub 1 h / 1–10 h / peste 10 h), instalat pe acest PC, licențe gratuite / aplicații și 100 % realizări. Implicit nu se întâmplă nimic. Colecțiile și sortarea ta nu sunt atinse niciodată: aplicația scrie și înlătură doar colecții create de ea (marcate cu un prefix în nume). Steam trebuie să fie închis, fiecare scriere face întâi o copie de siguranță, iar *Restaurează copia de siguranță* o pune la loc.
- **Curățarea licențelor gratuite știe ce este un pachet:** coloană nouă *Tip* (joc, demo, DLC, software, altele) și coloană *Realizări*, citite din magazinul Steam și ținute în cache 30 de zile, plus un filtru după tip, de exemplu numai *Demo*.
- **Jocurile cu realizări sunt protejate:** *protejează jocurile cu realizări* este pornit implicit. Asemenea licențe sunt gri, nu pot fi selectate și sunt lăsate în afara unei înlăturări, așa că jocurile gratuite cu realizări rămân, iar demo-urile pot pleca.
- **Teste:** 12 teste noi (`test_collections_tidy.py, test_license_cleanup.py`), 371 în total.

## [0.7.9] – 2026-12-19

### Reparat – Orele jocurilor pornite erau arătate prea mari
- **Orele jocurilor pornite:** cât timp un joc era în idle, prezentarea generală aduna tot timpul rulării peste numărul Steam. Dar biblioteca este reîmprospătată la fiecare câteva minute, iar numărul Steam conține deja o parte din rulare – așa că rularea era numărată de două ori. Un joc arăta de exemplu 30,8 / 26 h, deși avea de fapt 25,9 h, și părea că oprirea la țintă nu funcționează. Oprirea în sine a fost mereu corectă (fiecare joc rulează doar până la țintă + 6 min). Acum lista arată *orele de la pornire + timpul rulat* (numărul Steam câștigă doar când este mai mare).
- **Teste:** 3 teste noi (`test_live_hours.py`), 348 în total.

## [0.7.8] – 2026-12-19

### Adăugat – Administrator de salvări
- **Salvări:** un buton nou din Setări listează fiecare joc cu salvări Steam Cloud de pe acest PC (fișiere, mărime, ultima schimbare). Fă copii ale jocurilor alese sau ale tuturor, ca fișiere ZIP într-un folder de copii ales de tine, păstrează cele mai noi N pe joc și restaurează orice copie. Ca să muți salvările pe alt PC, copiază folderul de copii, alege-l acolo și restaurează. Ambele aplicații folosesc același format ZIP.
- **Restaurare sigură:** înainte de fiecare restaurare se face întâi o copie a fișierelor actuale (aceste copii de precauție nu sunt șterse niciodată), fișierele care nu sunt în copie sunt lăsate în pace, căile nesigure dintr-un ZIP sunt refuzate, iar aplicația te avertizează când Steam încă rulează.
- **Reparat:** butonul *Deschide* de lângă folderul de date arăta din v0.7.6 textul butonului pentru spațiul pe disc.
- **Teste:** 12 teste noi (`test_savegames.py`), 345 în total.

## [0.7.7] – 2026-12-19

### Securitate – Telecomandă de pe telefon criptată
- **HTTPS cu propriul certificat al PC-ului:** telecomanda de pe telefon rulează acum criptat (TLS). Programul își face propriul certificat la prima pornire; ambele programe îl împart (`remote_tls_cert.pem` lângă `config.json`).
- **Fixarea certificatului:** codul QR poartă amprenta certificatului. Aplicația de telefon acceptă doar acel certificat, așa că nimeni din același Wi-Fi nu poate asculta sau pretinde că este PC-ul tău. *Setări → Telecomandă de pe telefon* arată amprenta.
- **Certificat nou – tu alegi:** *niciodată*, *la fiecare pornire a programului* (implicit) sau *la fiecare X zile/săptămâni*. Telefoanele asociate îl preiau singure pe cel nou, asigurat printr-un secret din codul QR – nu este nevoie de o nouă scanare.
- **Browser:** telecomanda web arată câte un avertisment o singură dată pe certificat (făcut de noi, nu de o autoritate); este de așteptat. Criptarea poate fi oprită.
- **Teste:** 11 teste noi, 344 în total.

## [0.7.6] – 2026-12-19

### Adăugat – Spațiu pe disc și instalări
- **Spațiu pe disc și instalări:** un buton nou din Setări deschide o fereastră cu fiecare folder de bibliotecă Steam (spațiu liber și o bară de umplere), fiecare joc instalat după mărime cu data ultimei jucări, un *deschide folderul* și un buton *Dezinstalează în Steam* (dezinstalarea o face Steam).
- **Resturi:** cache-ul de shadere și fișierele din Atelier ale jocurilor care nu mai sunt instalate, plus descărcări abandonate și foldere temporare, cu mărimile lor. Resturile alese merg numai la coșul de reciclare (coșul Windows, coșul macOS, coșul Linux) – niciodată șterse definitiv și niciodată un folder de joc.
- **Teste:** 7 teste noi (`test_storage.py`), 333 în total.

## [0.7.5] – 2026-12-19

### Adăugat – Listă de dorințe și alarmă de oferte
- **Listă de dorințe:** un buton nou *Listă de dorințe …* din fila Pachete gratuite îți arată lista de dorințe Steam cu prețurile de azi, reducerile și când se termină fiecare – cea mai mare reducere întâi. Un dublu clic deschide pagina din magazin.
- **Alarmă de oferte:** setează o reducere minimă (implicit 50 %) și/sau o limită de preț și cât de des se verifică (ore, 0 = oprit). Ofertele noi sunt scrise în jurnal o dată pe preț; când o reducere se termină jocul este uitat, așa că următoarea este anunțată din nou (`wishlist_alerts.json`). Merge fără conectarea de la Pachete gratuite – lista de dorințe trebuie să fie publică sau să fie introdusă o cheie Web API.
- **Teste:** 8 teste noi (`test_wishlist.py`), 326 în total.

## [0.7.4] – 2026-12-19

### Adăugat – Activează multe chei Steam deodată
- **Activează chei:** un buton nou *Activează chei …* din fila Pachete gratuite deschide o fereastră. Lipește orice text (un e-mail, o pagină de bundle, o listă) – aplicația găsește fiecare cheie Steam din el și le activează pe contul tău una după alta, la câteva secunde distanță, folosind conectarea de la Pachete gratuite.
- Fiecare cheie își arată rezultatul (activată, o ai deja, nevalidă, deja folosită, lipsește jocul de bază, blocată pe regiune …). Când este atinsă limita pe oră a lui Steam, aplicația se oprește, iar restul rămân pe *așteaptă*. Fișierul de istoric `keys_redeemed.json` păstrează cheile doar scurtate (`ABCDE-*****-*****`).
- **Teste:** 8 teste noi (`test_key_redeem.py`), 318 în total.

## [0.7.3] – 2026-12-19

### Adăugat – Fișierul steamclient64.dll al lui Steam
- **Biblioteca proprie a lui Steam:** pe lângă `steam_api64.dll` al unui joc, aplicația poate vorbi acum cu Steam prin `steamclient64.dll` al clientului Steam însuși (cum face Steam Achievement Manager). Se potrivește mereu cu versiunea ta Steam și nu are nevoie de niciun joc instalat.
- *Automat* (implicit) folosește mai departe `steam_api64.dll` al unui joc și trece la biblioteca proprie a lui Steam doar când nu găsește niciunul. *Mereu cea a lui Steam* (Setări) o folosește de fiecare dată.
- **Teste:** 8 teste noi (`test_steamclient.py`), 310 în total.

## [0.7.2] – 2026-12-19

### Adăugat – Pauză cât timp joci tu însuți
- **Pauză cât timp joci tu însuți:** la fiecare 10 secunde aplicația se uită ce aplicații Steam rulează (registrul Windows, registry.vdf pe Linux). Când rulează un joc pe care aplicația nu l-a pornit, Timp de joc, Realizări și adunarea de cartonașe iau pauză – jocurile lor se opresc, iar cele întrerupte se întorc în capul cozii cu timpul deja rulat.
- După ce jocul tău este închis de aproximativ 20 de secunde, totul continuă singur. Uneltele care rulează mereu (Wallpaper Engine, SteamVR, pachete redistribuibile, medii de rulare Linux) nu contează; adaugă alte AppID-uri la *Nu contează ca joc*. Pornit implicit, se poate opri în Setări.
- **Teste:** 8 teste noi (`test_play_detect.py`), 302 în total.

## [0.7.1] – 2026-12-19

### Adăugat – Adună cartonașe de schimb
- **Adună cartonașe de schimb:** un buton nou *Cartonașe de schimb* din vederea Timp de joc citește pagina ta de insigne de pe steamcommunity.com (cu conectarea din fila Pachete gratuite) și listează fiecare joc care mai are cartonașe de dat, cele cu mai puține întâi.
- *Începe adunarea* ține în idle până la N dintre aceste jocuri deodată (implicit 4), se uită din nou la pagina de insigne la fiecare câteva minute (implicit 20), oprește jocurile ale căror cartonașe s-au terminat și le pornește pe următoarele, până nu mai rămâne niciunul. Jocurile excluse sunt lăsate deoparte; adunarea împarte cu celelalte moduri limita Steam de 32 de jocuri.
- **Teste:** 10 teste noi (`test_card_farming.py`), 294 în total.

## [0.7.0] – 2026-12-19

### Adăugat – Curăță licențele gratuite
- **Curăță licențele gratuite:** un buton nou *Curăță licențele gratuite …* din fila Pachete gratuite listează licențele gratuite de pe contul tău Steam pe care Steam te lasă să le înlături – aceeași listă ca în Steam › Cont › Licențe – cu căutare și un filtru *doar cele revendicate de această aplicație*.
- Alege rânduri, confirmă și sunt înlăturate unul câte unul, cu o scurtă pauză. Nimic nu este înlăturat de la sine. Pachetele înlăturate nu sunt revendicate din nou de rularea Pachetelor gratuite sau de paznic; unul poate fi luat înapoi doar cât timp este încă gratuit.
- **Teste:** 6 teste noi (`test_license_cleanup.py`), 289 în total.

## [0.6.9] – 2026-12-19

### Adăugat – Paznic pentru cadouri pe timp limitat
- **Paznic:** un rând nou din fila Pachete gratuite întreabă magazinul Steam la fiecare câteva ore (tu alegi câte, 0 = oprit) ce jocuri plătite sunt chiar acum reduse cu 100 % – gratuite de păstrat – și le revendică singur pe cele noi, cât timp aplicația este deschisă. Titlurile free-to-play sunt lăsate deoparte.
- Îți respectă limita de activări, sare peste ce ai, ai revendicat sau ai sărit deja și doar anunță ce a găsit când revendicarea automată este oprită sau nu ești conectat. *Verifică acum* îl rulează imediat; rândul arată următoarea și ultima verificare. Oprit implicit; ambele aplicații împart fișierul free_watch.json.
- **Teste:** 7 teste noi (`test_free_watch.py`), 283 în total.

## [0.6.8] – 2026-12-19

### Adăugat – Deblocare naturală a realizărilor
- **Deblochează natural:** un comutator nou din setări deblochează întâi realizările cele mai răspândite – sortate după câți jucători din lume le au – ca profilul tău să se umple cum s-ar umple la un jucător adevărat, nu în ordinea internă a jocului.
- **Pauze la întâmplare:** lângă *Pauză* există acum un câmp *până la*. Când este mai mare decât pauza, fiecare pauză dintre două realizări are o lungime întâmplătoare între ele (de exemplu 5–30 de minute). Previzualizarea și confirmarea o spun. Ambele sunt oprite implicit; purtarea veche rămâne aceeași.
- **Teste:** 4 teste noi (`test_natural_unlock.py`), 276 în total.

## [0.6.7] – 2026-12-19

### Adăugat – Vedere a realizărilor pentru fiecare joc (deblochează sau blochează realizări separate)
- **Clic dreapta pe un joc → Arată realizările:** o fereastră listează fiecare realizare a acelui joc cu starea ei, descrierea, data la care ai deblocat-o și câți jucători din lume o au. Cu căutare și filtru *Toate / Deblocate / Blocate*. Textele vin în limba clientului tău Steam.
- **Deblochează sau blochează la loc exact ce alegi** – cu o confirmare, salvat imediat pe Steam. Blocarea la loc (ca în Steam Achievement Manager) înlătură și data deblocării. Realizările protejate 🔒 (doar serverul jocului are voie să le schimbe) sunt lăsate deoparte. Rulările automate tot nu ating niciodată realizările de la sine.
- **Cum funcționează:** procesul de lucru are două moduri noi, `--list-achievements` și `--unlock` / `--lock` cu nume de realizări; Steam arată jocul ca pornit câteva secunde, cât citește sau salvează.
- **Teste:** 8 teste noi (`test_achievement_view.py`), 272 în total.

## [0.6.6] – 2026-12-19

### Adăugat – Pachete gratuite: doar cadouri, demo-urile oprite cu adevărat
- **Doar cadouri (−100 %):** un filtru nou lasă deoparte jocurile care sunt mereu gratuite (free-to-play) și păstrează doar cadourile pe timp limitat – cele care îți rămân pentru totdeauna odată revendicate. Aplicația întreabă magazinul Steam chiar înainte de revendicare (răspunsurile stau în cache o săptămână în `appdetails_cache.json`).
- **Demo-urile oprite cu adevărat:** cu *Demo-uri* oprit, demo-urile care se strecoară prin căutarea Steam sunt recunoscute acum după detaliile din magazin și lăsate și ele deoparte. Ambele filtre doar ascund pachete și nu sunt salvate niciodată ca sărituri, așa că oprirea lor aduce totul înapoi.
- **Teste:** 5 teste noi (`test_cost_filter.py`), 264 în total.

## [0.6.4] – 2026-12-19

### Securitate – Cookie-urile de conectare Steam în Managerul de acreditări Windows
- **Fără cookie-uri în text simplu:** pe Windows cele două cookie-uri Steam pentru Pachete gratuite (`sessionid`, `steamLoginSecure`) stau acum în Managerul de acreditări Windows (*Panou de control › Manager de acreditări › Acreditări Windows*, intrarea `SteamIdleAutomation/FreePackagesCookies`), criptate cu conectarea ta Windows. `config.json` păstrează doar câmpuri goale, așa că un folder de date copiat sau sincronizat nu mai poartă conectarea ta Steam.
- **Mutate automat:** cookie-urile lăsate de o versiune mai veche în `config.json` sunt mutate acolo la următoarea pornire și înlăturate din fișier. Ambele programe împart intrarea, așa că o singură conectare ajunge. Oprirea opțiunii *Salvează cookie-urile* o șterge. macOS și Linux păstrează deocamdată purtarea veche.
- **Teste:** 7 teste noi (`test_credstore.py`), 259 în total.

## [0.6.3] – 2026-12-19

### Adăugat – Realizări protejate și protecție la rambursare
- **Realizările protejate sunt sărite:** unele realizări pot fi acordate doar de propriul server al jocului (Steam Achievement Manager le numește *protected*). Aplicația le citește din cache-ul local al lui Steam (`appcache/stats/UserGameStatsSchema_<AppID>.bin`), nu mai încearcă să le deblocheze și socotește un joc terminat când rămân doar cele protejate. Lista le arată ca `🔒 n`.
- **Protecție la rambursare:** Steam rambursează un joc în 14 zile de la cumpărare dacă a fost jucat mai puțin de 2 ore. Jocurile pe care aplicația le vede prima dată sunt lăsate acum în pace până trec 14 zile sau se ating 2 ore, ca idle-ul să nu îți mănânce niciodată fereastra de rambursare. Aplicația ține minte când a văzut prima dată fiecare joc (`first_seen.json`, comun ambelor programe); la prima pornire de tot, fiecare joc este socotit vechi, deci nimic nu este ținut pe loc. Licențele gratuite nu contează, iar pornirea manuală a unui joc merge în continuare. Setare: *Protecție la rambursare* (pornită), zilele și orele sunt reglabile.
- **Teste:** 8 teste noi (`test_refund_protected.py`), 252 în total.

## [0.6.2] – 2026-12-19

### Adăugat – Pachete gratuite: verificări înainte de revendicare
- **Jocurile deținute, direct din contul tău Steam:** o singură cerere către Steam (`/dynamicstore/userdata`) listează fiecare aplicație și pachet pe care le ai, plus lista ta de dorințe și lista de ignorate. Pachetele pe care le ai deja nici nu mai sunt încercate. Setare: *Deținute, din contul Steam* (pornită).
- **Verificare prealabilă:** înainte de o revendicare, aplicația întreabă magazinul Steam dacă pachetul este un DLC sau o coloană sonoră al cărei joc de bază nu îl ai sau dacă nu are pagină în magazin pentru contul tău (blocat pe regiune, scos). Acestea sunt sărite imediat și salvate cu motivul, așa că nu costă niciuna din cele ~30 de activări la 90 de minute. Răspunsurile stau în cache o săptămână (`appdetails_cache.json`). Setare: *Verificare prealabilă* (pornită).
- **Filtre noi:** *Lasă deoparte jocurile ignorate* (pornit) și *Doar lista de dorințe* (oprit). Ele doar ascund pachete și nu sunt salvate ca sărituri, așa că oprirea lor aduce totul înapoi.
- **Teste:** 9 teste noi (`test_store_userdata.py`), 244 în total.

## [0.6.1] – 2026-12-19

### Adăugat – Versiuni portabile pentru Linux și macOS
- **AppImage pentru Linux:** fiecare lansare are acum `SteamIdleAutomation-v…-Python-Tkinter-linux-x86_64-Portable.AppImage` și `…-linux-arm64-Portable.AppImage` – un singur fișier, `chmod +x`, dublu clic. Nu se instalează nimic; `.tar.gz` și `.deb` rămân ca înainte.
- **ZIP portabil pentru macOS:** `…-Python-Tkinter-macos-arm64-Portable.zip` conține același `SteamIdleAutomation.app` semnat ad-hoc ca și `.dmg`, plus o scurtă notă *First Launch*. Dezarhivează, ține-l oriunde, pornește-l (prima dată: clic dreapta → *Deschide*).
- **Folderul de date lângă AppImage:** un AppImage rulează dintr-un folder temporar care se schimbă la fiecare pornire. Programul folosește acum ca folder propriu folderul în care stă fișierul `.AppImage`, așa că *Folder de date → Lângă program* și un `libsteam_api.so` pus lângă el funcționează.
- **Verificat în fiecare pull request:** o verificare nouă construiește și încearcă scurt AppImage-ul (x86_64 + ARM64) și ZIP-ul pentru macOS. 4 teste noi (`test_portable_builds.py`).

## [0.6.0] – 2026-12-19

### Reparat – Pachete gratuite: limita adevărată Steam și mesaje de eroare clare
- **Fără buclă de reconectare:** HTTP 403 de la Steam înseamnă acum *acest pachet este blocat pentru contul tău* (blocat pe regiune sau retras), nu *deconectat*. Înainte, un singur asemenea pachet (de exemplu SubID 105502) făcea aplicația să reînnoiască autentificarea de mii de ori. O frână de urgență oprește și ea lanțul după 3 reînnoiri de sesiune în 10 minute.
- **Limita adevărată Steam:** aproximativ 30 de licențe gratuite la 90 de minute, nu 50 pe oră. Aplicația își numără propriile activări (în comun pentru ambele programe) și ia singură pauză înainte ca Steam să refuze. Setări: *Limita Steam: max. activări* și *la (min)*, 0 = oprit, liber reglabile. Instalările noi încep cu 30 / 90; instalările existente păstrează 50 / 60 până le schimbi tu.
- **Toate cele 84 de coduri de rezultat Steam:** fiecare răspuns este sortat întâi după numărul lui (deținut, limită, lipsește jocul de bază, indisponibil, temporar, cont), iar coloana de note arată mesajul Steam în limba aplicației – cuvânt cu cuvânt când Steam trimite o pagină de eroare. Pachetele care au nevoie de un joc de bază sau sunt blocate pe regiune sunt sărite imediat, în loc să fie încercate iar.
- **Jurnal mai mic:** după 10 MB fișierul-jurnal este redenumit în `.1` (se păstrează cel mult 3 fișiere vechi).
- **Limite de jurnal la alegerea ta (fila Jurnal):** împarte jurnalul la orice mărime sau niciodată, păstrează oricâte părți vechi (0 = toate, cea mai veche pleacă întâi). O indicație explică faptul că fără împărțire nimic nu este șters automat și că doar „Golește fișierul” eliberează spațiu. „Golește fișierul” înlătură acum și părțile vechi; nivelul jurnalului s-a mutat din Setări în fila Jurnal.
- **Teste:** 21 teste noi (`test_claim_limits.py`), 231 în total.

## [0.5.9] – 2026-12-18

### Adăugat – o căsuță de căutare în fiecare coloană
- **Căutare pe coloană:** fiecare tabel are acum un rând de căsuțe de căutare chiar la capetele coloanelor – scrie în *Nume*, *AppID*, *Timp de joc*, *Stare* … și rămân doar rândurile potrivite. Mai multe căsuțe lucrează împreună.
- **Mic limbaj de căutare:** text simplu (literele mari/mici și ordinea cuvintelor nu contează), `!demo` ascunde potrivirile, `>20`, `<5`, `>=`, `<=`, `=` și `5..10` compară primul număr din celulă (ore, %, realizări), `a | b` găsește oricare dintre ele. *Esc* golește o căsuță; căsuțele active sunt scoase în evidență.
- **Unde:** tabelul bibliotecii (⏱ Timp de joc / 🏆 Realizări) și tabelul 🎁 Pachete gratuite. Jocurile pornite se actualizează în continuare cât timp este setat un filtru; coloana *#* păstrează poziția din lista întreagă.
- **Teste:** 10 teste noi (`test_column_filter.py`), 209 în total.

## [0.5.8] – 2026-12-18

### Adăugat – Setup combinat pentru Windows
- **Un singur Setup pentru ambele programe:** noul `SteamIdleAutomation-v…-Combo-Setup.exe` instalează Python/Tkinter și Flutter/Dart dintr-o singură mișcare. Fiecare program primește în continuare propriul nume, folder, intrare în meniul Start, dezinstalator și propria căutare de actualizări – Setup-ul combinat doar rulează cele două Setup-uri normale unul după altul, pe tăcute.
- **Este și actualizator:** pornit din nou, actualizează programele deja instalate, în folderul lor existent și pentru aceiași utilizatori. Pagina *pregătit* arată ce se întâmplă, de exemplu *actualizare 0.5.7 → 0.5.8* sau *instalare nouă*.
- **Alege:** ambele sunt bifate; debifează-l pe cel pe care nu îl vrei. Pictogramele de pe desktop și *Pornește după instalare* sunt opționale.
- **Fiecare Setup este și actualizator:** Setup-urile Python/Tkinter și Flutter/Dart observă acum o instalare existentă și întreabă doar ce este nevoie – fără pagini repetate pentru licență, folder, meniul Start sau sarcini. Păstrează folderul, scurtăturile și modul de instalare, închid programul pornit și arată *Actualizare 0.5.7 → 0.5.8* înainte să actualizeze pe loc. Setările și progresul rămân.
- **Verificat în fiecare pull request:** un test Windows construiește Setup-ul combinat cu Setup-uri de probă, îl rulează de două ori (instalare, actualizare) și verifică dacă există două programe separate în două foldere.

## [0.5.7] – 2026-12-18

### Adăugat – Telecomandă de pe telefon
- **Controlează de pe telefon:** *Setări → Telecomandă de pe telefon*. Pornește-o, scanează codul QR și browserul telefonului arată prezentarea generală: progres, timp rămas, jocuri pornite și pornire/oprire pentru ⏱ Timp de joc, 🏆 Realizări și 🎁 Pachete gratuite.
- **Ca o aplicație pe ecranul principal:** iPhone *Partajează → Adaugă la ecranul principal*, Android *Instalează aplicația*. Aspect Steam întunecat, engleză și germană.
- **Liste și jocuri separate:** Timp de joc, Realizări și Pachete gratuite cu căutare și filtre; pornește sau oprește un joc cu o atingere; schimbă numărul de jocuri simultane; citește jurnalul.
- **Notificări:** rulare pornită, terminată sau oprită, joc ajuns la țintă, pachete adăugate.
- **Sigur:** oprită implicit. Fiecare cerere are nevoie de codul de asociere din 8 caractere; 10 coduri greșite blochează acea adresă un minut; *Cod nou* deconectează fiecare telefon. Realizările pornesc doar după o confirmare pe telefon. Pe drum: Tailscale.
- **O singură telecomandă pentru ambele programe:** Python/Tkinter și Flutter/Dart servesc aceeași pagină și același API.
- **Pregătit pentru o aplicație nativă:** un API documentat, cu versiuni (`docs/REMOTE_API.md`), cu o listă de capabilități, un flux de evenimente pentru notificări push și un format QR pe care îl poate citi o aplicație.
- **Teste:** 13 teste noi (`test_remote_server.py`), 191 în total.

## [0.5.6] – 2026-12-18

### Reparat – O singură listă în ordinea pornirii și file de stare pentru Realizări
- **Fără jocuri ascunse la pornire:** cu o țintă de timp de joc, doar orele adevărate de la Steam hotărăsc ce este terminat. Jocurile trecute în `done.json` de o rulare mai veche apăreau ca rămase, dar erau sărite pe tăcute la pornire (de exemplu 30 de jocuri la 25,x din 26 h).
- **O singură listă, lucrată de sus în jos:** la ⏱ Timp de joc, jocurile pornite, în așteptare și rămase împart o listă în ordinea aleasă. Un joc pornit nu mai sare într-un bloc de sus; stă unde îl pun orele lui și urcă live.
- **File la Realizări:** *Toate / Rămase / Gata / Verificate – protejate / Sărite* deasupra tabelului, ca filele de la Pachete gratuite. Înlocuiesc fereastra separată *Arată lista*.
- **Pachete gratuite:** linkul *Sărite* deschide fila *Sărite* în locul unei ferestre separate; *Reîncearcă cele refuzate* stă lângă file.
- **Teste:** 178 în total.

## [0.5.5] – 2026-12-18

### Adăugat și reparat – Ordinea timpului de joc și o oprire sigură la țintă
- **Ordine pentru ⏱ Timp de joc:** o casetă nouă *Ordine* deasupra tabelului: *întâi cel mai puțin timp rămas* (implicit – jocurile cele mai apropiate de țintă pornesc întâi), *întâi cel mai mult timp rămas*, *nume A → Z / Z → A* și *aleatoriu* (cu *Amestecă din nou*). Sortează la fel tabelul și coada de pornire și este salvată ca `playtime_order`.
- **Jocurile în așteptare apar în ordinea reală a pornirii:** tabelul le lista după nume, așa că următoarele jocuri păreau întâmplătoare. Următorul joc care pornește este acum mereu sus.
- **Jocurile noi păstrează ordinea:** jocurile găsite de reîmprospătarea automată se așază în ordinea aleasă, în loc să fie adăugate la sfârșit.
- **Niciodată peste țintă:** jocurile în așteptare își primesc timpul de joc proaspăt la fiecare reîmprospătare, așa că un joc care a primit timp de joc în altă parte nu mai este pornit cu timpul lui rămas vechi, prea lung. Jocurile care și-au atins deja ținta sunt scoase și nu pornesc niciodată.
- **Teste:** 12 teste noi (`test_playtime_order.py`), 175 în total.

## [0.5.4] – 2026-12-18

### Reparat – toată biblioteca este găsită din nou (peste 1.500 de titluri în loc de ~600)
- **Format nou al cache-ului Steam:** clienții Steam recenți nu mai țin lista locală de aplicații într-un singur fișier (`appcache/appinfo.vdf`), ci în 256 de fișiere mici (`appcache/appinfo/appinfo_00.vdf` … `appinfo_ff.vdf`). Aplicația nu cunoștea acest format, nu găsea titluri locale și arăta doar ce întoarce Steam Web API (aproximativ 600 de jocuri deținute și jucate). Licențele gratuite, jocurile free-to-play nejucate, uneltele și software-ul din clientul Steam local s-au întors.
- Clienții Steam mai vechi, cu un singur fișier, merg mai departe.
- **Teste:** 2 teste noi, 163 în total.

## [0.5.3] – 2026-12-18

### Adăugat – program propriu cu nume, jurnal al modificărilor și căutare de actualizări proprii
- **Nume clar peste tot:** titlul ferestrei, *Aplicații și caracteristici* din Windows, meniul Start și scurtătura de pe desktop spun acum *Steam Idle Automation v0.5.3 (Python/Tkinter)*. Scurtăturile vechi numite *(Python)* sunt înlocuite la actualizare.
- **Jurnal propriu al modificărilor:** acest fișier. Programul Flutter/Dart îl are pe al lui (`CHANGELOG-Flutter.md`).
- **Căutare de actualizări:** la pornire aplicația caută o lansare mai nouă și arată doar schimbările acestui program. *Actualizează acum* descarcă și pornește propriul Setup; copiile portabile deschid pagina de descărcare. Setări: *Caută o versiune mai nouă la pornire* și *Caută acum actualizări*.
- **Nume noi de fișiere:** `…-Python-Tkinter-Setup.exe`, `…-Python-Tkinter-Portable.exe`, `…-Python-Tkinter-macos-arm64.dmg`, `…-Python-Tkinter-linux-….tar.gz/.deb`.
- **Teste:** 7 teste noi (`test_updater.py`), 161 în total.

## [0.5.2] – 2026-12-16

### Reparat – pachete Windows curate, numere reale de realizări și numărul corect al versiunii
- **Python și Flutter nu se mai suprascriu unul pe altul:** ambele Setup-uri pentru Windows foloseau același AppId, folder și nume de scurtătură, așa că instalarea unuia îl înlocuia pe celălalt, iar scurtătura putea porni aplicația greșită. Ediția Python are acum propriul AppId, folder și scurtătura *Steam Idle Automation (Python)*; ediția Flutter se instalează ca *Steam Idle Automation (Flutter)* și înlătură resturile vechi Python din folderul ei.
- **Nume clare de fișiere:** `…-Flutter-Setup.exe`, `…-Flutter-Portable.zip`, `…-Python-Setup.exe` și `…-Python-Portable.exe`.
- **Numerele de realizări se încarcă pentru toată biblioteca:** aplicația Flutter întreba Steam o dată pe joc (aproximativ 1.800 de cereri deodată); Steam le frâna pe cele mai multe, iar acele jocuri rămâneau *rămase (?)*. Acum cere 100 de jocuri pe cerere, ca aplicația Python, repetă cererile frânate cu pauze tot mai lungi, iar jocurile fără realizări (servere dedicate, unelte) sunt recunoscute ca atare.
- **Versiunea corectă peste tot:** titlul ferestrei și bara laterală arătau fix *v2.2* / *v2.3*; versiunea vine acum dintr-o singură constantă.
- **Teste:** 2 teste Flutter noi (`ach_counts_test.dart`), 43 în total.

## [0.5.0] – 2026-12-15

### Adăugat – Aplicația Python: ordinea listei, file de stare și dale pe care se poate da clic la Pachete gratuite
- **Ordinea listei** cu aceleași 8 opțiuni ca în aplicația Flutter: realizări (întâi cele mai multe/puține), nume A–Z / Z–A, AppID (întâi cele mai noi/vechi), stare și aleatoriu. Doar sortează din nou ce este deja încărcat – fără o nouă căutare în magazin.
- **File de stare** deasupra tabelului Pachete gratuite: *Toate*, *Rămase*, *Adăugate* și *Sărite*, fiecare cu numărul ei.
- **Dale pe care se poate da clic:** *Potriviri* arată tot, *Adăugate* sare la cele adăugate, *Timp rămas* la cele rămase.
- **Ordine separată pentru căutarea în magazin** (relevanță, cele mai noi, cele mai bune recenzii), salvată ca `free_store_sort_by`. Setările vechi se mută automat, așa că ambele aplicații citesc acum `free_sort_by` la fel (ordinea listei).
- **Salvarea păstrează setările celeilalte aplicații:** aplicația Python nu mai aruncă, când salvează `config.json`, cheile pe care le cunoaște doar aplicația Flutter.
- **Teste:** 8 teste noi (`test_free_view.py`), 154 teste Python în total.

## [0.4.1] – 2026-12-14

### Reparat
- **Clic pe X care trecea prin fereastra maximizată pe Windows 10/11 cu HiDPI și mai multe monitoare (`src/steam_idle/app.py`):**
  - Pornită recunoașterea nativă Windows **Per-Monitor V2 DPI Awareness** (`SetProcessDpiAwarenessContext(DPI_AWARENESS_CONTEXT_PER_MONITOR_AWARE_V2)` cu variantă de rezervă) înainte de crearea `tk.Tk()`, iar geometria ferestrei și înălțimea rândurilor din tabele sunt scalate curat prin `get_ui_scale()`. Dispare astfel nepotrivirea Windows 10/11 la DPI amestecat, din cauza căreia un clic pe butonul **X** din dreapta sus al unei ferestre maximizate putea trece prin ea și închide o fereastră maximizată din spate (de exemplu un browser); în plus, interfața este clară pe ecrane 4K/HiDPI.
  - Adăugată o pază împotriva reintrării (`_closing`) și un `root.destroy()` amânat cu 50 ms în `on_close()`, ca Windows să termine mereu ciclul de evenimente `WM_NCLBUTTONUP` / `WM_SYSCOMMAND(SC_CLOSE)` pe fereastra noastră înainte să o scoată.

## [0.4.0] – 2026-12-14

### Adăugat și îmbunătățit
- **Pachete gratuite → Timp de joc și Realizări, trimise live în timp real (`src/steam_idle/app.py`, `src/steam_idle/i18n.py`):**
  - Fiecare pachet revendicat cu succes de firul **🎁 Pachete gratuite** — fie din lanțul continuu, dintr-o probă timpurie de ieșire din pauză sau dintr-o revendicare separată cu clic dreapta — este trimis acum **imediat, în timp real (0 ms)** direct în `self.games` și în ambele tabele de prezentare, **⏱ Timp de joc** și **🏆 Realizări**, în contoare și în estimări (chiar și când Timp de joc/Realizări stau, fără să aștepte o reîncărcare manuală sau cache-ul Steam Web API).
  - Planificatoarele pornite **⏱ Timp de joc** și **🏆 Realizări** primesc jocul proaspăt revendicat direct în cozile lor live (respectând ordinea activă a realizărilor); planificatoarele aflate pe **⏸ În așteptare** se trezesc automat după o scurtă pauză de 2,5 s, ca clientul Steam local să fi înregistrat noua licență înainte de `SteamAPI_Init`.
  - `_merge_live_library()` păstrează jocurile trimise în timp real când răspunsurile Steam Web API rămân în urmă, așa că un joc proaspăt revendicat nu dispare niciodată pentru o clipă, iar importurile doar cu SubID programează automat o aliniere a bibliotecii în fundal.

## [0.3.9] – 2026-12-14

### Adăugat și îmbunătățit
- **Bară de titlu întunecată pe Windows 10/11, care rămâne întunecată și fără focalizare (`src/steam_idle/app.py`):**
  - Atribute DWM native Windows (`DWMWA_USE_IMMERSIVE_DARK_MODE`, `DWMWA_CAPTION_COLOR = #171a21`, `DWMWA_TEXT_COLOR`, `DWMWA_BORDER_COLOR`) aplicate ferestrei principale și fiecărui dialog (`tk.Toplevel`); dispare bara albă, strălucitoare, de sus când fereastra pierde focalizarea.
- **Alegere curată în listele derulante, fără marcaj albastru lipicios (`src/steam_idle/app.py`):**
  - `selectbackground` / `selectforeground` de la `TCombobox` se potrivesc cu tema întunecată a câmpurilor, iar selecția textului se șterge automat după `<<ComboboxSelected>>` în fiecare listă derulantă (ordinea realizărilor, sortarea Pachetelor gratuite, Setări, nivelul de depanare etc.).
- **Clic dreapta pentru a porni și revendica un singur element în toate cele 3 moduri (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/i18n.py`):**
  - **⏱ Timp de joc:** clic dreapta pe orice joc → **▶ Ține acum acest joc în idle** (pornește o rulare doar cu acel joc sau îl ridică în capul unei cozi active prin `enqueue_games(..., front=True)`).
  - **🏆 Realizări:** clic dreapta pe orice joc → **🏆 Deblochează acum realizările acestui joc** (pornește imediat sau îl ridică în capul unei cozi active de realizări).
  - **🎁 Pachete gratuite:** clic dreapta pe orice pachet → **➕ Revendică acum acest pachet** (află SubID-ul dacă e nevoie, revendică direct în fundal, actualizează tabelul live și `claimed_free.json` și trezește Timpul de joc/Realizările pornite).

## [0.3.8] – 2026-12-14

### Adăugat – Prima lansare stabilă pentru mai multe platforme (Windows x64, macOS Apple Silicon ARM64, Linux x86_64 și ARM64)
- **Suport complet pentru macOS Apple Silicon (ARM64) și Linux (x86_64 + ARM64):**
  - **Găsirea Steamworks pe mai multe platforme (`src/steam_idle/steamworks.py`):** găsește și verifică automat bibliotecile Steamworks native potrivite sistemului și arhitecturii procesorului — **Windows** PE64 `steam_api64.dll`, **macOS** Mach-O `arm64` / Universal2 `libsteam_api.dylib` (intră curat în `.app` și în arborii Unity `.bundle`) și **Linux** ELF64 (`x86_64` și `aarch64`) `libsteam_api.so`.
  - **Foldere Steam, configurare și curățenie pe mai multe platforme (`src/steam_idle/library.py`, `src/steam_idle/config.py`, `src/steam_idle/cleanup.py`, `src/steam_idle/steam_login.py`):**
    - Recunoaște automat Steam pe **macOS** (`~/Library/Application Support/Steam`) și **Linux** (nativ `~/.steam/steam`, `~/.local/share/Steam`, plus instalările **Flatpak** și **Snap**).
    - Căi de configurare proprii sistemului (`~/Library/Application Support/Steam Idle Automation` pe macOS, `$XDG_CONFIG_HOME/steam-idle-automation` pe Linux, `app_dir()` care știe de pachetul `.app` pe macOS).
    - Recunoașterea clientului Steam (`pgrep`) și un **Repornește Steam** blând pe macOS (`Steam.app`) și Linux (nativ și Flatpak).
    - Căutare extinsă a mini-browserului Chromium/Chrome/Edge/Brave/Vivaldi pe macOS și Linux și curățare POSIX sigură a profilurilor vechi.
  - **Finisaje Tkinter pentru macOS și Linux (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`, `start.sh`):**
    - Clic dreapta nativ pe macOS (`<Button-2>` și `Ctrl+Click`), derulare fluidă cu trackpadul pe macOS și derulare cu rotița prin `<Button-4>`/`<Button-5>` pe Linux X11 peste tot, fonturi potrivite sistemului, pictograme PNG pentru fereastră (`root.iconphoto`), mesaje `dll_missing` neutre față de platformă și un lansator executabil din sursă, `start.sh`.
- **Împachetare automată pentru mai multe platforme și CI pe 4 sisteme (`packaging/make_icon.py`, `packaging/build.py`, `.github/workflows/tests.yml`, `.github/workflows/release.yml`):**
  - Generator de pictograme numai cu biblioteca standard, care produce `assets/icon.ico`, `assets/icon.png` (256×256) și `assets/icon.icns` pentru Apple (16–512 px).
  - Fiecare lansare construiește, încearcă scurt și publică acum **8 fișiere** pe 4 calculatoare native GitHub Actions (`windows-latest`, `macos-latest`, `ubuntu-latest`, `ubuntu-24.04-arm`):
    - **Windows x64:** `SteamIdleAutomation-v0.3.8-portable.exe` și `SteamIdleAutomation-v0.3.8-setup.exe`
    - **macOS Apple Silicon (ARM64):** `SteamIdleAutomation-v0.3.8-macos-arm64.dmg` (pachet `.app` semnat ad-hoc + legătură simbolică `Applications` + notă pentru prima pornire)
    - **Linux x86_64:** `SteamIdleAutomation-v0.3.8-linux-x86_64.tar.gz` (portabil + `install.sh` / `uninstall.sh` / `.desktop`) și `SteamIdleAutomation-v0.3.8-linux-amd64.deb`
    - **Linux ARM64:** `SteamIdleAutomation-v0.3.8-linux-arm64.tar.gz` (portabil + `install.sh` / `uninstall.sh` / `.desktop`) și `SteamIdleAutomation-v0.3.8-linux-arm64.deb`
    - **ZIP cu sursa și pachet GHCR:** `steam-idle-automation-0.3.8.zip` și `ghcr.io/rheinwolf/steam-idle-automation:0.3.8`

## [0.3.7] – 2026-12-14

### Reparat
- **Tabelul de realizări și coada de pornire se potrivesc acum 1:1 (nimic nu mai sare la clic pe Pornește) (`src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Înainte, jocurile deja trecute în `achievements_done.json`, care mai aveau realizări protejate de server sau din DLC-uri (de exemplu `244 / 1001`), erau arătate tot ca **`○ deschis`** în capul tabelului **🏆 Realizări** înainte de clicul pe Pornește — iar la Pornește erau sărite, așa că toată lista sărea la cu totul alte jocuri și înapoi la Oprește.
  - Aceste titluri deja prelucrate primesc acum propria stare clară **`✔ verificat (protejat)`** (`ROW_CHECKED`), direct sub titlurile cu adevărat rămase, așa că rândurile rămase arătate înainte de Pornește se potrivesc 1:1 cu `select_achievement_games()` (exact în ordinea aleasă) și nu mai sar la pornire sau oprire, iar cardul **Gata** arată exact restul adevărat.
- **Meniu la clic dreapta în tabelul de prezentare (`src/steam_idle/app.py`, `src/steam_idle/scheduler.py`):**
  - Un clic dreapta pe orice joc **`✔ verificat (protejat)`** / **`✔ gata`** din **🏆 Realizări** oferă **↻ Verifică din nou realizările** (îl scoate din `achievements_done.json` și îl pune live la coadă dacă rularea de realizări este activă), alături de **🌐 Deschide pagina din magazinul Steam** și **📋 Copiază AppID**.

## [0.3.6] – 2026-12-14

### Adăugate
- **Ordine reglabilă pentru deblocarea și prezentarea realizărilor (`src/steam_idle/config.py`, `src/steam_idle/scheduler.py`, `src/steam_idle/progress.py`, `src/steam_idle/app.py`):**
  - Listă derulantă nouă **Ordine** chiar deasupra tabelului **🏆 Realizări** (și sincronizată în **Setări → Extra**), păstrată ca `achievements_order` în `config.json`, cu **7 moduri de sortare**:
    - **📈 Progres (cel mai aproape de 100 %)** *(implicit)*
    - **🏆 Întâi cele mai multe realizări (descrescător)** — de la cele mai multe trofee pe joc la cele mai puține
    - **🏆 Întâi cele mai puține realizări (crescător)**
    - **🎯 Întâi cele mai multe realizări rămase**
    - **🔤 Nume (A → Z)** și **🔤 Nume (Z → A)**
    - **🎲 Aleatoriu** — stabil la reîmprospătări, cu un buton propriu **🔀 Amestecă din nou** care face la clic o ordine nouă la întâmplare
  - **Reordonarea cozii live și potrivirea exactă cu tabelul:** schimbarea ordinii (sau un clic pe **🔀 Amestecă din nou**) actualizează imediat tabelul de prezentare, dialogul cu previzualizarea cozii și orice coadă de realizări **pornită chiar acum** (`Scheduler.reorder_pending`), fără să întrerupă jocurile active; jocurile proaspăt revendicate sau găsite se așază automat în ordinea aleasă, iar rândurile în așteptare apar exact în ordinea execuției.

## [0.3.5] – 2026-12-14

### Reparat
- **Probele la întâmplare și cele din pauză care eșuează se întorc imediat la locul lor (fără rânduri verzi înțepenite) (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Înainte, probele la întâmplare din `run_deep_sanity_probe()` trimiteau `CLAIM_CLAIMING` (fixând pachetul, verde, în capul listei **🎁 Pachete gratuite**) și nu îl resetau niciodată când proba eșua, așa că probele refuzate se adunau pentru totdeauna în capul listei, pauză după pauză.
  - Probele la întâmplare eșuate (`CLAIM_ERROR` / `CLAIM_RATE_LIMITED`) și probele eșuate din fundal, luate în timpul pauzei din adâncul catalogului, trimit acum imediat `"waiting"` și pun fiecare probă refuzată înapoi exact la locul ei sortat (`○ Așteaptă`), fără să o fixeze sus.
  - Eliminată o cursă între firul de lucru și interfață în `_upsert_free_row(..., update_state=False)`, așa că o desenare `CLAIM_CLAIMING` aflată la coadă nu mai poate suprascrie o stare pe care firul de lucru a resetat-o deja la `"waiting"`; stările `CLAIM_CHECKING` / `CLAIM_CLAIMING` rămase în urmă sunt șterse la repornirea după pauză sau la oprirea lanțului.
- **Culori de stare mai clare în tabelul Pachete gratuite (`src/steam_idle/app.py`):**
  - **Chihlimbariu cald (`#f0b429`)** este folosit acum pentru cererile în curs (`⏳ Se verifică…` / `▶ Se adaugă…`), iar **verde (`#a4d007`)** este păstrat strict pentru pachetele **adăugate cu adevărat** (`✔ Adăugat`) — ca probele în curs să nu arate ca pachete adăugate.

## [0.3.4] – 2026-12-14

### Îmbunătățit
- **Probă la întâmplare din tot catalogul împotriva grupurilor de 3+ pachete gratuite blocate (`src/steam_idle/freepackages.py`, `src/steam_idle/app.py`):**
  - Înainte să intre într-o pauză de 50/h după 3 refuzuri Steam la rând (`HTTP 500`), revendicarea încearcă acum până la **2 pachete noi la întâmplare**, luate din **tot** catalogul rămas (la fiecare încercare alt pachet, niciodată din cele încercate deja).
  - Dacă un pachet la întâmplare reușește (`CLAIM_OK`), este dovedit 100 % că Steam **nu** este în pauză: toate cele 3 eșecuri la rând se pun imediat la socoteală pentru limita lor de sărire automată de 3×, iar revendicarea continuă fără pauză falsă — chiar și când 3, 10 sau mai multe pachete blocate pe regiune sau pe vârstă stau spate în spate chiar în capul catalogului (și chiar dacă proba nr. 1 nimerește, cu ghinion, tot un pachet blocat!).
  - Și probele automate din pauză iau la întâmplare din tot catalogul rămas, așa că niciun grup din față nu mai poate întârzia recunoașterea timpurie a sfârșitului pauzei.
- **Rezumat mai curat al setărilor în `debug_log.py`:** expresia regulată care ascunde `sessionid=` / `steamLoginSecure=` a fost rafinată, ca substituenții deja curățați, cum ar fi `free_sessionid=<set len=24>`, să nu fie rescriși de două ori, dar orice valoare reală să fie ascunsă în continuare.

## [0.3.3] – 2026-12-14

### Adăugate
- **Meniu la clic dreapta pentru sărire manuală la Pachete gratuite (`src/steam_idle/app.py`, `src/steam_idle/virtual_table.py`, `src/steam_idle/freepackages.py`):**
  - Un clic dreapta pe orice rând din **🎁 Pachete gratuite** îl marchează imediat și deschide un meniu întunecat în stil Steam cu **⏭ Sari peste pachet** (sau **↻ Anulează săritura** dacă este deja sărit), **🌐 Deschide pagina din magazinul Steam** și **📋 Copiază AppID / SubID**.
  - **Funcționează live chiar și într-o pauză activă:** o suprapunere live, sigură între fire, duce săriturile manuale direct în orice lanț de Pachete gratuite sau buclă de probe pornită, așa că un pachet înțepenit este sărit chiar la proba următoare, fără oprire sau repornire.
  - **Categorie proprie „👤 Sărit manual” (`SKIP_CAT_MANUAL`):** păstrată în `claimed_free.json`, arătată corect ca *Sărit – Sărit manual* în tabelul principal (chiar și după repornire) și listată cu propria culoare și propriul filtru în dialogul cu detalii de la **`X sărite ↗`** (cu **↻ Reîncearcă selecția** dintr-un clic).

## [0.3.2] – 2026-12-14

### Îmbunătățit
- **Bare de derulare mereu vizibile, mai mari și cu contrast puternic pentru cataloage uriașe (`src/steam_idle/virtual_table.py`, `src/steam_idle/app.py`):**
  - **Mâner de cel puțin 10 % (`MIN_THUMB_FRACTION = 0.10`):** chiar și cu 25.000–100.000+ de rânduri în **🎁 Pachete gratuite**, mânerul de tras rămâne generos (~35–45 px înălțime) în loc să se strângă la o așchie microscopică de 1–2 px, și acoperă liniar toată lista, de la rândul #1 până la ultimul.
  - **Aspect permanent, mai lat (~19 px), cu contrast puternic:** mâner albastru-oțel (`#5a84ab` cu 3 linii de prindere, care se luminează la `#7cc7f4` / `#66c0f4` la trecere sau tragere) pe o șină întunecată `#12161d` — nu se pierde niciodată în panou și nu se ascunde singur.
  - **Așezare care nu se taie nicăieri:** barele de derulare verticale sunt așezate întâi (`side="right"`) în `VirtualTable`, Setări, dialogul cu cele sărite și dialogurile cozilor, iar bara nativă `ScrolledText` din fila Jurnal, care se ascundea singură, a fost înlocuită cu aceeași `ttk.Scrollbar` permanentă.

## [0.3.1] – 2026-12-14

### Adăugate
- **Sărire automată a pachetelor gratuite de nerevendicat / blocate pe regiune după 3 refuzuri confirmate (`src/steam_idle/freepackages.py`):**
  - Dacă un singur pachet gratuit eșuează separat cu o eroare Steam (de exemplu `HTTP 500` din cauza unei restricții de regiune, a unei limite de vârstă sau a unei licențe stricate) de **3 ori** (reglabil prin `Sari automat după eșecuri`, `0 = oprit` în **Setări → Pachete gratuite**), este sărit automat și salvat în `claimed_free.json`, ca să nu mai blocheze capul cozii.
  - **100 % sigur față de pauze:** refuzurile sunt numărate **doar** când o revendicare de mai târziu din aceeași rulare reușește (`CLAIM_OK`), ceea ce dovedește că Steam nu este într-o pauză de 50/h — pachetele bune refuzate împreună într-o pauză adevărată nu sunt sărite niciodată pe nedrept. Reîncercările după un singur eșec sunt strecurate în siguranță printre pachete care merg, iar probele din pauză trec mai departe de cele eșuate înainte, așa că niciun pachet stricat nu poate întârzia recunoașterea timpurie a sfârșitului pauzei.
- **Dialog cu detalii „Sărite ↗” la clic, sub „Adăugate” (`src/steam_idle/app.py`):**
  - Un clic pe **`X sărite ↗`** direct sub cardul **Adăugate** din **🎁 Pachete gratuite** deschide o prezentare cu căutare și filtru pe categorii, care listează **fiecare** pachet sărit cu AppID/SubID, categorie (**✖ Refuzat (3×)**, **🔒 Necesită joc de bază**, **– Niciun SubID gratuit**, **● Deja deținut**), motivul exact și ora.
  - Include **dublu clic / `Enter`** pentru pagina din magazinul Steam a pachetului, plus butoanele **↻ Reîncearcă selecția** și **↻ Reîncearcă toate cele refuzate** dintr-un clic.

## [0.3.0] – 2026-12-14

### Adăugate
- **Jurnal de depanare continuu și configurabil (`src/steam_idle/debug_log.py`):**
  - **Trei niveluri de jurnal**, de ales în **Setări → Extra** și direct în bara de unelte a filei **📜 Jurnal** (au efect imediat și rămân în `config.json`):
    - **Oprit (`off`):** nu scrie nimic pe disc (nu se creează niciun fișier-jurnal).
    - **Doar ce e important (`important`, implicit):** notează începutul și sfârșitul sesiunii, schimbările de setări și de stocare, încărcările bibliotecii, pornirile/opririle/așteptările/rezumatele, avertismentele, erorile și excepțiile neprinse.
    - **Tot (`all`):** urmă completă de diagnostic din fiecare subsistem (`app`, `config`, `ui`, `lib`, `sched`, `pool`, `worker --debug`, `login` prin CDP, `free` cu HTTP din magazin/reîncercări/429/SubID/revendicare/probe din pauză, `cleanup`, cârligele de excepții `crash`/`tk`).
  - **Un singur fișier continuu, cu rânduri goale între sesiuni:** toate jurnalele se adaugă continuu în `steam_idle.log` (nesuprascris niciodată la repornire); fiecare pornire nouă pune **3 rânduri goale** și un antet clar de sesiune (versiune, PID, sistem, Python, nivel, folder de date).
  - **Ascunderea automată a secretelor:** cheile Steam Web API, `sessionid`, `steamLoginSecure` și tokenurile Steam brute sunt curățate mereu (`<REDACTED>`) înainte să fie scrise pe disc sau arătate în interfață.
  - **Bară de unelte mai bună în fila 📜 Jurnal:** comutator live de nivel, căsuță opțională **Arată aici detaliile de depanare** (pentru a urmări în fereastră urmele `[DEBUG/...]`), calea și mărimea fișierului afișate live, plus butoanele **📄 Deschide fișierul jurnal**, **📂 Deschide folderul**, **🧹 Golește fereastra** și **🗑 Golește fișierul** dintr-un clic.

## [0.2.9] – 2026-12-14

### Reparat
- **Preluarea cookie-urilor în mini-browser cu Microsoft Edge pe Windows 11 (`src/steam_idle/steam_login.py`):**
  - Pe Windows 11, relansatorul de compatibilitate al lui Edge pornea un proces copil (`--edge-skip-compat-layer-relaunch`) și încheia PID-ul lansatorului după ~0,3 s, așa că `capture_steam_login()` raporta „anulat” cu fereastra de conectare încă deschisă și nu prelua niciodată cookie-urile după conectare.
  - Acum trimite `--edge-skip-compat-layer-relaunch`, `--disable-background-mode` și `--no-service-autorun`, urmărește dacă mini-browserul trăiește prin CDP (`/json/list` și WebSocket) în loc să se încreadă în PID-ul lansatorului, închide blând instanța izolată prin CDP `Browser.close` (fără procese orfane și cu cookie-urile scrise curat), șterge înainte de pornire orice blocare veche `steam_login_profile` și deschide pagina obișnuită de început a magazinului Steam în loc de `/account/licenses/`, înainte să se închidă singur.

## [0.2.8] – 2026-12-14

### Adăugate
- **Conectare Steam integrată prin mini-browser și reînnoire automată a sesiunii la 24 h (`src/steam_idle/steam_login.py`):**
  - **Butonul `🌐 Autentificare Steam` dintr-un clic**, direct în **🎁 Pachete gratuite** și la **Setări → Pachete gratuite** – gata cu scormonitul manual după `sessionid` și `steamLoginSecure` în uneltele de dezvoltare ale browserului (F12)!
  - Deschide o fereastră curată de mini-browser, fără rame (cu Microsoft Edge preinstalat pe Windows sau cu Chrome/Brave), direct pe pagina oficială Valve `store.steampowered.com/login/`, cu un profil izolat (`Documents\Steam Idle Automation\steam_login_profile`). Merge cu parolă, Steam Guard și cod QR din Steam Mobile; preia și verifică automat ambele cookie-uri prin CDP numai pe localhost și închide singur mini-browserul.
  - **Reînnoire automată peste noapte a cookie-urilor de 24 de ore:** dacă bifezi o dată în mini-browser căsuța *„Ține-mă minte”* a lui Steam, lanțul Pachetelor gratuite reînnoiește automat, pe tăcute, în fundal (`--headless=new`), tokenurile `steamLoginSecure` expirate după 24 de ore și rulează 24/7 fără întrerupere. Include un buton **✖ Șterge profilul de autentificare** în Setări, pentru o deconectare curată oricând.

## [0.2.7] – 2026-12-14

### Adăugate
- **Marcajul întregului rând și dublu clic spre magazinul Steam în toate tabelele de prezentare (`VirtualTable`):**
  - Un clic pe orice rând din **🎁 Pachete gratuite**, **⏱ Timp de joc** sau **🏆 Realizări** marchează tot rândul de la stânga la dreapta (`#2e5c8a`) și ține marcajul lipit exact de acel joc, chiar la derulare sau la sortare live.
  - Un dublu clic pe un rând (sau `Enter`) deschide direct în browser pagina din magazinul Steam a jocului sau pachetului (`store.steampowered.com/app/<appid>/` sau `/sub/<subid>/`).

### Reparat
- **Prăbușirea `UnicodeEncodeError: 'charmap'` a procesului de lucru în `.exe` împachetat (`entry.py` și `worker.py`):** UTF-8 impus cu `errors="replace"` pe `stdout`/`stderr`, o variantă de rezervă cu tampon UTF-8 în `say()` și pornirea `--worker` protejată, ca numele de realizări cu alte alfabete sau emoji să nu mai declanșeze niciodată o fereastră de excepție PyInstaller.
- **Acoperire completă, 100 %, a catalogului de Pachete gratuite (`29,082 / 29,082` în loc de `20,704 / 29,082`):** paginarea întregului catalog la căutările după relevanță / cele mai multe realizări folosește acum ordinea deterministă `Released_DESC` a lui Valve (dispar cele ~15–35 % dubluri dintre pagini, cauzate de indicele de relevanță schimbător), iar intrările de cache vechi, incomplete, sunt completate automat, cu păstrarea tuturor numerelor de realizări.
- **Expirarea sesiunii Steam peste noapte fără blocaj și reînnoire automată `sessionid`:** înainte să se oprească la `CLAIM_AUTH_ERROR`, `claim_free_license` verifică acum o dată din nou `verify_session()`, ca să preia cookie-urile `sessionid` schimbate sau să excludă o sughițare trecătoare; dacă cookie-urile chiar expiră peste noapte (limita Steam de ~24 h), Pachetele gratuite arată o stare și un semn în pagină în loc să înghețe interfața cu o fereastră modală, iar Timp de joc și Realizări merg mai departe.

## [0.2.6] – 2026-12-14

### Reparat
- **Căutarea de Pachete gratuite nu se mai oprește după câteva mii de elemente (`src/steam_idle/freepackages.py`):**
  - **Continuare răbdătoare după `HTTP 429`, cu numărătoare inversă live:** căutarea din magazinul lui Valve frânează cererile rapide după ~20–30 de pagini, timp de 1–3 minute (asta depășea înainte plafonul de 30 s și întrerupea căutarea). Acum căutarea salvează imediat cache-ul, încetinește adaptiv ritmul paginilor (bază `0.4 s`, puțin mai rar după fiecare 429), așteaptă singură să treacă limita (`15 s → 30 s → 60 s …`) cu o numărătoare inversă live și continuă fără cusur până la 100 % (sau până la pauza manuală).
  - **Revenire după erori trecătoare de rețea, `IncompleteRead` și pagini goale în mijlocul catalogului:** acum prinde `http.client.HTTPException` (de exemplu `IncompleteRead`), repetă automat răspunsurile `5xx`, cele expirate sau cu JSON tăiat, repetă paginile goale primite în mijlocul catalogului în loc să declare greșit căutarea încheiată și prinde în firul interfeței orice excepție neașteptată, ca nicio căutare să nu se termine pe tăcute.

## [0.2.5] – 2026-12-14

### Adăugate
- **Reîmprospătare automată la pornire și în timpul rulării + mod de așteptare pentru jocuri noi:**
  - **Bibliotecă proaspătă la pornire:** un clic pe **▶ Pornește** la **⏱ Timp de joc** sau **🏆 Realizări** aduce acum mereu întâi ultima ta bibliotecă Steam (la Realizări cu tot cu progresul la zi), așa că jocurile proaspăt adăugate sunt luate imediat.
  - **Reîmprospătare periodică live (`auto_refresh_minutes`, implicit `3 min`, `0 = off`):** cât timp Timp de joc sau Realizări este activ ori în așteptare, biblioteca se reîmprospătează automat în fundal (cu o îmbinare sigură a diferențelor, ca progresul să nu fie numărat de două ori sau să sară înapoi) și pune imediat la coadă jocurile noi în planificatoarele pornite.
  - **Trezire imediată de la Pachete gratuite:** când **🎁 Pachete gratuite** revendică jocuri noi, o reîmprospătare din fundal trezește automat **🏆 Realizări** și **⏱ Timp de joc**, ca jocurile noi să fie deblocate și ținute în idle fără pauze.
  - **Mod de așteptare (`watch_for_new_games`, pornit implicit):** când Timp de joc sau Realizări termină toate jocurile rămase (sau pornește cu 0), rămâne pregătit în **⏸ În așteptare** (etichetă chihlimbarie în antet + numărătoare live până la următoarea verificare) și așteaptă jocuri noi până când apeși tu **■ Oprește**. **Reîncarcă** merge acum live și în timpul rulărilor și al așteptării.

## [0.2.4] – 2026-12-14

### Adăugate
- **Tabele virtualizate pentru tot catalogul (`src/steam_idle/virtual_table.py`) – TOATE pachetele derulabile la 60 FPS:**
  - **🎁 Pachete gratuite:** vechea limită de 450 de rânduri afișate a fost eliminată complet (limitele `active`/`pending`/`done`). Fiecare pachet încărcat sau importat (10.000–66.000+ de intrări) este acum în lista derulabilă – ordonat Active → toate cele rămase/în așteptare → toate cele adăugate/sărite → toate cele deja deținute – cu o coloană nouă de rang **`#`** și un indicator live al zonei vizibile (`Rows 1–18 of 66,122`).
  - **⏱ Timp de joc și 🏆 Realizări:** și tabelul bibliotecii folosește acum `VirtualTable`, așa că bibliotecile cu peste 10.000 de titluri rămân fluide.
  - **Verificare rapidă a deținerii, din cache:** căutările de deținere în fișierul local Steam `packageinfo.vdf` sunt ținute în cache (TTL de 30 s, golit la reîncărcarea bibliotecii), așa că sosirea în timp real a peste 66.000 de pachete nu blochează niciodată firul interfeței.

## [0.2.3] – 2026-12-14

### Adăugate
- **Estimare adaptivă a timpului în toate cele 3 moduri (`src/steam_idle/eta.py` + `eta_stats.json` păstrat):**
  - **⏱ Timp de joc:** arată durata rămasă și data/ora așteptată a finalului (`Azi HH:MM`, `Mâine HH:MM`, ziua săptămânii sau data), atât dinainte, cât și live în timpul rulării, ținând cont de rezerva comună de 32 de locuri și de timpul suplimentar măsurat al proceselor de lucru (sau `∞` în modul nesfârșit).
  - **🏆 Realizări:** folosește numerele cunoscute de realizări rămase pe joc + pauza setată + timpul suplimentar învățat pe joc al clientului Steam și arată durata estimată, ora de final, ritmul în jocuri/oră și treapta de precizie (`aproximativ` → `învață` → `precis`).
  - **🎁 Pachete gratuite:** card propriu **Timp estimat (toate rămase)** cu o estimare grosieră imediat la pornire, protecție împotriva vârfurilor în primele 90 de secunde ale ferestrei de 50/h și apropiere Empirical-Bayes de ritmul real peste ore și rulări de mai multe zile, păstrat în `Documents\Steam Idle Automation\eta_stats.json` (după 2+ zile de rulare, estimarea arată exact ritmul tău pe termen lung, și după reporniri), plus o **estimare live a căutării** în timpul `⚡ Încarcă TOATE`.

## [0.2.2] – 2026-12-13

### Adăugate
- **Rezervă comună de 32 de locuri Steam (`SteamSlotPool`) și Pornește / Oprește complet independente:**
  - **⏱ Timp de joc**, **🏆 Realizări** și **🎁 Pachete gratuite** pot fi pornite și oprite acum complet independent – oprirea unuia nu le mai oprește pe celelalte, iar Timp de joc + Realizări pot rula deodată, împărțind limita strictă Valve de 32 de procese fără ciocniri de AppID.
  - **Avertisment live la 32 de locuri**, atât în Setări, cât și în eticheta din antet, ori de câte ori împărțirea combinată atinge `32 / 32` (de exemplu `31 Playtime + 1 Achievements`): orice alt joc adevărat pornit în Steam nu va mai strânge timp de joc.
- **Ore nelimitate pe rundă (`hours_per_game = 0`) și mod nesfârșit:**
  - Cu **Max. ore pe rundă** pus pe `0`, limita pe rundă dispare și contează doar **Ținta de timp de joc** (fiecare joc merge direct până la țintă + 6 min).
  - Cu **Max. ore pe rundă** și **Ținta de timp de joc** puse ambele pe `0`, idle-ul merge la nesfârșit (`∞`) până la Oprește, cu un avertisment clar în Setări că jocurile nu se schimbă automat între ele.
- **Încarcă TOATE pachetele gratuite în timp real + cache păstrat pe disc (`Documents\Steam Idle Automation\free_cache.json`):**
  - Aduce **toate** pachetele gratuite potrivite (fără limita de 250 de elemente!) în pagini de câte 100, cu încărcarea live a realizărilor, sortare descrescătoare live chiar în tabel pe măsură ce sosesc titluri cu mai multe realizări, umplere imediată din cache la repornire sau la schimbarea filtrului și pauză/continuare (`⚡ Load ALL` / `🔄 Rescan`).
  - Revendicarea merge acum continuu (implicit `free_batch_size = 0`) direct din catalogul sortat live, în timp ce sosesc pagini noi, iar în locul lui `Batch x/50` există o bară de progres pentru toate pachetele potrivite.

### Modificat
- **Scoasă vechea căsuță „Deblochează realizări” din Setări → Extra:** idle-ul de timp de joc și deblocarea realizărilor sunt acum separate curat, 100 %, prin propriile vederi din Prezentarea generală.

## [0.2.1] – 2026-12-13

### Adăugate
- **Probă automată în pauză (`free_cooldown_probe_enabled`, implicit la fiecare 60 s):**
  - Se reglează în **Setări → 🎁 Pachete gratuite – lanț automat și pauză**: încearcă primul pachet refuzat la fiecare N secunde (implicit 60 s) în timpul pauzei glisante Valve de 50/oră. Dacă se eliberează locuri mai devreme (de exemplu fiindcă ai adăugat pachete mai înainte într-un browser sau prin SteamDB), revendicarea continuă imediat, în loc să aștepte toate cele 61 de minute.
- **Reluare de la început fără pierderi după pauză (`probe_cooldown_ready` și `rejected_items`):**
  - Fiecare pachet refuzat în timpul pauzei sau chiar înaintea ei (fie limită declarată, fie refuzuri HTTP 500 la rând) este păstrat și încercat din nou de la indicele 0, în ordinea descrescătoare a realizărilor, după ce se termină pauza – niciun joc nu rămâne în urmă.

### Modificat
- **🎁 Pachete gratuite mutate în Prezentarea generală ca a 3-a vedere (`⏱ Playtime` | `🏆 Achievements` | `🎁 Free Packages`):**
  - Navigare mai curată la primul nivel (`Overview`, `Settings`, `Log`) și o zonă compactă cu prezentare, căutare și filtre pentru Pachetele gratuite, care lasă cât mai mult loc tabelului live cu 6 coloane.
- **Setările sesiunii web și ale lanțului automat mutate în Setări:**
  - `sessionid` / `steamLoginSecure`, `✔ Test session`, păstrarea cookie-urilor, limitele pentru lot, pauză și distanță, intervalul probei automate și etapele lanțului stau acum ordonat în **Setări**, la un clic distanță prin **⚙ Sesiune și lanț**.

## [0.2.0] – 2026-12-13

### Adăugate
- **Prezentare live amănunțită în fila 🎁 Pachete gratuite:**
  - Tabel complet cu 6 coloane colorate (`Game / Package`, `App / SubID`, `🏆 Achievements`, `Source`, `Status`, `Detail / Reason`), care se actualizează live pe loc (`○ Waiting` → `⏳ Checking…` → `▶ Adding…` → `✔ Added` / `● Owned` / `⏸ Cooldown` / `– Skipped` / `✖ Error`), cu o bară de progres pentru lot și un banner vizibil cu numărătoarea inversă a pauzei.
- **Sortare 🏆 Întâi cele mai multe realizări (`achievements_desc`, implicită la presetările cu realizări):**
  - Aduce în ~2 s numărul exact de realizări pentru pachetele gratuite pe care nu le ai (`IPlayerService/GetTopAchievementsForGames/v1` în loturi de 100 cu cheie API sau, fără cheie, în paralel prin calea publică `GetGlobalAchievementPercentagesForApp/v2`) și așază candidații strict descrescător, ca jocurile cu cele mai multe realizări să fie revendicate primele.
- **Buton ✔ Testează sesiunea și verificare automată la pornire (`verify_session`):** verifică cookie-urile `sessionid` + `steamLoginSecure` la `store.steampowered.com/account/licenses/`, arată numele contului conectat și reînnoiește automat `g_sessionID`.

### Reparat
- **Sesiune cu CookieJar (repară bucla de redirecționări 302 din cauza căreia erau sărite toate paginile din magazin):** `SteamWebSession` folosește acum un `http.cookiejar.CookieJar` adevărat, așa că redirecționările Steam cu `Set-Cookie` reușesc curat și fiecare pagină free-to-play citită conectat își dă `AddFreeLicense(subid)` exact.
- **Recunoaștere exactă a pauzei Steam de 50/oră:** recunoaște drept pauză HTTP 429, JSON `success == 84`, `purchaseresultdetail` / `purchase_result_detail == 53`, mesajele de limită în engleză și germană și 3 refuzuri la rând (de exemplu HTTP 500) – și nu îngroapă niciodată definitiv în `claimed_free.json` elementele limitate sau eșuate.

## [0.1.9] – 2026-12-13

### Adăugate
- **Fila 🎁 Pachete gratuite și lanț automat (merge continuu în fundal – nu ia niciodată pauză ca o filă de browser):**
  - **Căutare amănunțită de pachete gratuite în magazinul Steam, cu filtre:**
    - Presetări dintr-un clic: **📦 TOATE pachetele** (~66k+), **🎮 Toate fără demo-uri** (~29k+), **🏆 Fără demo-uri + realizări** (~10k+) și **🎯 Jocuri + realizări** (~7.6k+).
    - Căsuțe fine pentru tip (`Games`, `Demos`, `DLCs`, `Software / Tools`, `Soundtracks`, `Mods`), filtre pentru funcții (`Only with Steam Achievements`, `Only with Trading Cards`, `Skip already owned`), căutare opțională după cuvinte, sortare (`Relevance`, `Newest first`, `Best rated`) și un tabel live de previzualizare.
  - **Import SteamDB / SubID:** lipește SubID-uri sau scriptul de pe `https://steamdb.info/freepackages/` – scoate curat SubID-urile și sare peste pachetele deja deținute direct prin `appcache/packageinfo.vdf` (<10 ms).
  - **Revendicare `AddFreeLicense` care respectă limita:** ține cont de limita Valve de 50 de pachete gratuite pe oră, cu mărime de lot reglabilă (implicit 45), pauză (implicit 61 min), distanță între cereri, tratarea HTTP 429 și păstrare în `claimed_free.json`.
  - **Lanț automat de la cap la coadă:** leagă fără cusur **1. Adaugă pachete gratuite → 2. Reîncarcă biblioteca → 3. Deblochează realizări → 4. Timp de joc în idle**, cu o **buclă continuă** opțională care așteaptă în fundal să treacă pauza de o oră și ia automat următorul lot.
  - **Sesiune web Steam cu intimitatea pe primul loc:** `sessionid` și `steamLoginSecure` rămân implicit doar în RAM (niciodată în jurnal, niciodată scrise în `config.json`, decât dacă pornești tu anume *Salvează cookie-urile*).

## [0.1.8] – 2026-12-13

### Adăugate
- **Curățare automată a resturilor Steam (`cleanup_steam_leftovers`, pornită implicit):**
  - După ce un proces de lucru termină un joc **neinstalat** (fără `appmanifest_<appid>.acf` în vreo bibliotecă Steam), aplicația curăță automat folderul-schelet gol `steamapps/shadercache/<appid>` (0 fișiere) și cheia de registru orfană `HKCU\Software\Valve\Steam\Apps\<appid>` creată de Steam – jocurile instalate cu adevărat și cache-urile care nu sunt goale nu sunt atinse niciodată.
- **Butoane de întreținere Steam dintr-un clic, în Setări:**
  - **🧹 Curăță acum resturile Steam** curăță folderele goale de cache de shadere și cheile de registru orfane strânse până acum în toate bibliotecile Steam.
  - **🔄 Repornește Steam** repornește blând clientul Steam (`steam.exe -shutdown` → pornire din nou fără deconectare), ca să dispară imediat ciudățenia din memoria lui, care arată jocuri ca „instalate”.
- Indicație clară (pe panou, în Setări și în jurnal după o rulare) care explică: jocurile neinstalate care apar trecător ca „instalate” în Steam ocupă 0 octeți pe disc și revin la normal imediat după repornirea Steam.

### Modificat
- Procesele de lucru nu mai setează `SteamOverlayGameId`, așa că overlay-ul Steam nu se mai agață degeaba de procesul fără fereastră din fundal.

## [0.1.7] – 2026-12-13

### Adăugate
- **Cheie API și SteamID64 opționale (merge din prima, fără configurare):**
  - Când nu este introdusă nicio cheie Steam Web API, aplicația recunoaște automat contul Steam activ din `config/loginusers.vdf` (cu `userdata/` ca rezervă), încarcă toată biblioteca direct din cache-ul clientului Steam local și citește numerele de realizări salvate local din `appcache/stats/*.bin` cu un cititor rapid care sare peste rest (<1 s pentru sute de jocuri).
  - Când este setată o cheie API, ea rămâne activă în **modul hibrid** (Steam Web API + cache local), pentru timpii de joc compleți din cloud de pe toate dispozitivele și numere de realizări 100 % complete de la început.
- Indicator live pentru **modul activ** și un dialog de comparație **ℹ️ Avantaje și dezavantaje** la **Setări → Cont Steam (opțional)**, plus un tabel amănunțit de comparație în `README.md`.

### Modificat
- Prima pornire nu mai deschide cu forța fila Setări când nu este setată nicio cheie API – biblioteca se încarcă imediat din clientul Steam local.

## [0.1.6] – 2026-12-13

### Adăugate
- Setare separată **Jocuri simultane (1–32)** pentru modul Realizări (`achievements_max_parallel`, implicit: **1**), complet independentă de limita de jocuri paralele a idle-ului de timp de joc.
- Previzualizarea live a ritmului, dialogul de confirmare și cardul **Rulează acum** (`0 / 1` în vederea Realizări față de `0 / 30` în vederea Timp de joc) arată acum limita proprie a Realizărilor.

## [0.1.5] – 2026-12-13

### Reparat
- Un clic pe **Pornește** în prezentarea **🏆 Realizări** pornește acum direct modul Realizări (în loc să treacă înapoi la Timp de joc), iar textul butonului se adaptează automat (**▶ Pornește (Timp de joc)** / **▶ Pornește (Realizări)**).
- Adăugată o previzualizare live în cuvinte simple la **Setări → Ritmul realizărilor**, ca `Max. per game (0 = all)` față de `Delay (sec.)` să fie clar dintr-o privire.
- Idle-ul de timp de joc cu realizări pornite nu mai cere statisticile jocurilor fără realizări rămase, iar realizările protejate de server nu mai țin jocurile neterminate pentru totdeauna.

## [0.1.4] – 2026-12-13

### Adăugate
- **Prezentare completă a realizărilor** alături de cea a timpului de joc, comutată direct în fila Prezentare generală (**⏱ Timp de joc** | **🏆 Realizări**):
  - Arată fiecare titlu din biblioteca ta – întâi jocurile pornite, apoi cele cu realizări rămase (întâi cele mai apropiate de 100 %), jocurile terminate (100 %), cele fără realizări, titlurile excluse și cele filtrate – cu `unlocked / total`, bară de progres pe joc și stare.
  - Bară de progres generală pentru realizările tuturor jocurilor socotite care au realizări, cu jocurile terminate și totalul `unlocked / total`.
  - Încărcare automată în fundal a numerelor de realizări pentru toată biblioteca prin API-ul în loturi al lui Steam (`IPlayerService/GetTopAchievementsForGames/v1/`), plus actualizarea live a tabelului și a progresului la fiecare realizare deblocată.
- **Arată lista** se adaptează acum la modul activ al prezentării (arată fie coada timpului de joc, fie jocurile cu realizări rămase și câte mai sunt).

### Modificat
- **Doar 🏆 Realizări** sare automat peste jocurile care au deja 100 % realizări (și cele cu 0 realizări) fără să pornească procese degeaba, le ia întâi pe cele mai apropiate de 100 % și trece prezentarea pe **🏆 Realizări**.

## [0.1.3] – 2026-12-13

### Adăugate
- Setări pentru ritmul realizărilor (atât pentru **Doar realizări**, cât și pentru idle-ul de timp de joc):
  - **Max. pe joc** (`--achievements-max`, `0 = all`): limitează câte realizări sunt deblocate pe joc într-o rulare. Jocurile cu realizări încă blocate nu sunt marcate ca gata în `achievements_done.json`, așa că rularea următoare continuă curat.
  - **Pauză (sec.)** (`--achievements-delay`, `0 = instant`): așteaptă un număr reglabil de secunde între realizări și cheamă `StoreStats()` după fiecare deblocare, ca Steam să noteze ore diferite, iar Oprește să reacționeze totuși imediat.
- **Folder de date** comun, de ales în Setări (implicit: `Documents\Steam Idle Automation` – comun pentru Setup, `.exe`-ul portabil și rulările din sursă), comutabil între **Documente (comun)**, **Lângă program (portabil)**, **AppData** și **Folder propriu…**, cu butoanele **Răsfoiește…** și **Deschide**. Fișierele existente `config.json` / `done.json` / `achievements_done.json` sunt importate automat la prima pornire, fără ca originalele să fie șterse.

### Modificat
- Fila Setări se poate derula acum, așa că Salvează și Resetează rămân la îndemână pe ecrane mai mici sau la o scalare DPI mare în Windows.

## [0.1.2] – 2026-12-13

### Reparat
- Realizările merg acum și cu copiile `steam_api64.dll` din SDK 1.35–1.49, care nu exportă `SteamAPI_SteamUserStats_v011` sau `SteamUserStats()`: legătura obține acum `ISteamUserStats` prin `SteamClient()` → `SteamAPI_ISteamClient_GetISteamUserStats`, cu versiunea ABI exactă recunoscută din exporturile DLL-ului (fără nepotriviri de vtable).
- `load_stats()` așteaptă acum până când starea realizărilor utilizatorului chiar a sosit de la Steam (nu doar numărul din schemă), repetă la nevoie o dată `StoreStats()` după prelucrarea callbackurilor și sare, la căutarea automată, peste DLL-urile străvechi dinainte de 1.24, fără exporturi plate pentru realizări.

## [0.1.1] – 2026-12-13

### Reparat
- Fluxul de lansare pentru Windows face acum probele scurte ale programului prin `python packaging/build.py --smoke-test` (`subprocess.run`) în loc de PowerShell, așa că `.exe`-ul portabil și `.exe`-ul de Setup ajung sigur în GitHub Releases.

## [0.1.0] – 2026-12-13

### Adăugate
- Cititor al bibliotecii din clientul Steam local (`appcache/appinfo.vdf`, `appcache/packageinfo.vdf` și `userdata/<id>/config/localconfig.vdf`): găsește licențe gratuite, jocuri nejucate sau jucate puțin și aplicații/unelte deținute pe care Steam Web API le omite, împreună cu timpul lor local adevărat și semnele pentru realizări.
- Programe Windows gata de folosit – fără instalare de Python:
  - **Portabil** (`SteamIdleAutomation-v0.1.0-portable.exe`): un singur `.exe` de sine stătător, care își ține setările, progresul și jurnalele chiar lângă el.
  - **Setup** (`SteamIdleAutomation-v0.1.0-setup.exe`): Setup Inno cu intrare în meniul Start, scurtătură opțională pe desktop, dezinstalator și datele utilizatorului ținute curat în `%APPDATA%\Steam Idle Automation`.
- Căutare automată a unui `steam_api64.dll` în jocurile tale Steam instalate (de preferință un DLL modern pe 64 de biți cu suport pentru realizări; un DLL pus manual lângă program are în continuare întâietate).
- Pictograma aplicației (`assets/icon.ico`), script local de construire (`packaging/build.py`) și construirea automată a lansărilor Windows în GitHub Actions.

### Modificat
- Programele împachetate pornesc procesele din fundal prin `--worker` în loc de `python -m steam_idle.worker`.
- Rezumatul bibliotecii din jurnal numără acum toate aplicațiile și uneltele găsite local, nu doar pe cele instalate.

## [0.0.9] – 2026-12-13

### Adăugate
- Mai multe surse: licențe gratuite (`include_free_sub`), titluri pe care Valve încă nu le-a verificat, fiecare aplicație/unealtă/software instalat în orice folder de bibliotecă Steam și propriile tale AppID-uri.
- Filtre în prezentarea generală: Jocuri, Gratuite, Aplicații și unelte, AppID-uri proprii, plus o căutare după nume. Doar titlurile care trec de filtre sunt ținute în idle.
- Buton 🔄 Reîncarcă; biblioteca se încarcă automat când se deschide fereastra.

### Modificat
- Prezentarea generală arată mereu toată biblioteca: tip, ore (jucate / țintă), progres în procente și stare (pornit, în așteptare, rămas, gata, exclus, filtrat) pentru fiecare titlu. Titlurile pornite sunt primele.
- Bara de progres generală acoperă acum toată biblioteca (titlurile excluse și filtrate nu contează).

### Reparat
- Un mesaj de eroare la încărcarea bibliotecii putea prăbuși fereastra în loc să fie arătat.

## [0.0.8] – 2026-12-13

### Adăugate
- Buton „Doar 🏆 Realizări”: deblochează toate realizările fiecărui joc care are, fără idle de timp de joc. Fiecare joc este deschis doar câteva secunde, până la numărul setat de jocuri deodată. Lista de excluderi rămâne valabilă; jocurile fără realizări sunt sărite.
- Fișier de progres separat `achievements_done.json`; lista celor terminate arată realizările deblocate pe joc, iar jurnalul totalul rulării.
- Opțiunea `--achievements-only` pentru procesul de lucru.

## [0.0.7] – 2026-12-13

### Modificat
- „Sari peste jocurile de peste” este acum **ținta de timp de joc**: fiecare joc rulează doar până trece cu puțin de țintă (+6 minute de rezervă), de exemplu 12,5 h jucate și ținta 13 h → rulează 0,6 h. „Ore pe joc” este acum limita de sus pentru o rulare.
- Coada începe cu jocurile cele mai apropiate de țintă. Lista arată cât va rula fiecare joc, iar estimarea timpului rămas folosește durata proprie a fiecărui joc.
- Un joc întrerupt de limita de sus nu este marcat ca gata, așa că rularea următoare îl continuă.

## [0.0.6] – 2026-12-13

### Adăugate
- Prezentare live: tabel cu jocurile pornite, cu stare, timp rulat, timp rămas și o bară de progres; carduri pentru pornite, în așteptare, gata și timpul total rămas; bară de progres generală; listele „Urmează” și „Terminate în această rulare”.
- Aspect modern, întunecat, cu file (Prezentare generală, Setări, Jurnal).

### Modificat
- Setările sunt grupate și explicate; câmpul AppID de probă este marcat clar ca fiind doar pentru butonul Testează, iar prezentarea generală spune că Pornește încarcă automat toată biblioteca.

## [0.0.5] – 2026-12-13

### Adăugate
- Interfață grafică (`start.bat`): câmpuri pentru cheia API (ascunsă), SteamID64, ore pe joc, jocuri deodată, limita timpului de joc, lista de excluderi, realizări și limbă; butoanele Testează, Arată lista, Pornește, Oprește și Resetează lista celor gata; jurnal live și rând de stare.
- Încărcarea bibliotecii prin `IPlayerService/GetOwnedGames`, inclusiv jocurile free-to-play jucate, cu mesaje clare pentru o cheie greșită sau un profil privat.
- Coadă cu până la 32 de jocuri paralele, care sare peste cele gata, excluse și jucate mult; progresul se salvează în `done.json`, setările în `config.json`.
- Durata totală estimată în vederea listei.
- Oprire curată a tuturor jocurilor la Oprește și la închiderea ferestrei.
- Fișiere-jurnal `steam_idle.log` (interfața) și `test_worker.log` (scriptul de probă).

## [0.0.4] – 2026-12-13

### Adăugate
- Procesul din fundal `steam_idle.worker`: se înregistrează la Steam cu AppID-ul unui joc prin `steam_api64.dll` (ctypes), rulează un timp setat și se închide curat.
- Suport pentru diferite versiuni SDK (`SteamAPI_InitFlat`, `SteamAPI_Init`, `SteamInternal_SteamAPI_Init`; ISteamUserStats v010–v013 și accesul vechi; opțional `RequestCurrentStats`).
- Deblocare opțională a tuturor realizărilor (`--achievements`, oprită implicit).
- Oprire prin fișier de stop, prin supravegherea procesului părinte sau cu Ctrl+C.
- `test_worker.bat`: probă cu dublu clic, cu AppID 480 (Spacewar), timp de 2 minute.
- Teste automate cu biblioteci Steam false și un flux de lucru pentru teste.

## [0.0.3] – 2026-12-13

### Reparat
- Fluxul de lansare ia acum codul cu git simplu, pentru că `actions/checkout` nu suportă depozite SHA-256.

## [0.0.2] – 2026-12-13

### Adăugate
- Scheletul proiectului: README, licență MIT, `.gitignore`, jurnal al modificărilor.
- Flux automat pentru lansări și pachete (GitHub Actions).
- Ghid de instalare și foaie de parcurs.
- Traduceri ale README-ului și ale jurnalului modificărilor în 16 limbi (`docs/i18n/`).

## [0.0.1] – 2026-12-13

### Adăugate
- Primul commit: depozitul cu README-ul lui.
