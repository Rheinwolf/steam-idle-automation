# Telecomanda de pe telefon 📱

Controlează programul de pe PC cu telefonul – fără cloud, fără cont. Telefonul vorbește direct cu PC-ul tău.

## Două căi

| | Pagină în browser | Aplicația de telefon |
|---|---|---|
| Instalează | nimic – deschide pagina, *Adaugă la ecranul principal* | Android `.apk` / iPhone `.ipa` din lansare |
| Mai multe PC-uri | nu | da |
| Notificări în fundal | limitat | da |

## Pornește-o (PC)

*Setări → Telecomandă de pe telefon* (2.8.9)

**1. Pornește**

Vezi și controlează acest program de pe telefon. Trei pași și ești gata.

**2. Unde vrei să folosești telefonul?**

- **Doar acasă:** Telefonul și PC-ul sunt în același Wi-Fi. Nu mai este nimic de configurat.
- **Acasă și pe drum:** Acasă totul merge în continuare prin Wi-Fi-ul tău. Pe drum se adaugă propria ta cutie poștală Cloudflare gratuită. Asociezi telefonul o singură dată, iar el comută singur între cele două.

## Asociere (telefon)

### Doar acasă

1. Telefonul trebuie să fie în același Wi-Fi ca acest PC.  
2. Deschide aplicația de telefon, atinge „Adaugă PC” și scanează acest cod QR. Fără aplicație: scanează-l cu camera și deschide linkul în browser.  
3. Dacă Windows întreabă de firewall, apasă „Permite accesul”.  
Faci asta o singură dată pentru fiecare telefon.  

### Acasă și pe drum

1. Deschide aplicația de telefon. Nu contează unde ești, merg și datele mobile, și un VPN.  
2. Atinge „Adaugă PC” și scanează acest cod QR.  
O dată pentru fiecare telefon ajunge. După aceea comută singur: acasă Wi-Fi-ul tău, pe drum cutia ta poștală.  
Nu arăta codul nimănui altcuiva, pentru că lasă un telefon înăuntru.  

## Instalează aplicația

- **Android:** descarcă `SteamIdleAutomation-vX.Y.Z-Android.apk`, deschide-l, permite o dată *Instalarea aplicațiilor necunoscute*. Actualizările se instalează peste versiunea veche.
- **iPhone:** descarcă `…-iOS-unsigned.ipa`, instalează cu [Sideloadly](https://sideloadly.io/) și cu Apple ID-ul tău gratuit. Apple lasă asemenea aplicații să ruleze 7 zile; Sideloadly le reînnoiește cât timp rulează pe PC.

## Ce poți face

Prezentare generală cu progres și timp rămas; pornește/oprește Timp de joc, Realizări și Pachete gratuite; liste cu căutare; pornește jocuri separate; schimbă numărul de jocuri deodată; citește jurnalul; primește notificări (țintă atinsă, pachete adăugate, rulare terminată). Realizările pornesc doar după o confirmare pe telefon.

**Alarmă de offline:** dacă un PC nu poate fi găsit timp de 30 de minute (15–240, de setat pentru fiecare PC), telefonul te anunță o dată, și încă o dată când revine.

## Securitate

- **Oprită implicit.**
- Fiecare cerere are nevoie de codul de asociere; 10 coduri greșite blochează acea adresă un minut. *Cod nou* deconectează toate telefoanele.
- **Criptat (0.7.7):** HTTPS cu un certificat pe care îl face chiar PC-ul. Codul QR poartă amprenta lui, așa că aplicația acceptă doar PC-ul *tău* (pinning) – nimeni din același Wi-Fi nu poate asculta. Din 0.8.2 certificatul este făcut cu biblioteca verificată `cryptography`/OpenSSL.
- **Certificat nou:** niciodată / la fiecare pornire (implicit) / la fiecare X zile sau săptămâni. Telefoanele asociate îl preiau singure.
- Un browser avertizează o dată pentru fiecare certificat (făcut de PC) – este normal.

## Rămâne asociat (1.2.2)

- Codul de asociere, parola de asociere, cheia Steam API, cheia IsThereAnyDeal și cheia AI sunt păstrate **criptat** în `config.json` (Windows DPAPI – doar contul tău Windows de pe acest PC le poate deschide). Valorile necriptate ale versiunilor mai vechi sunt criptate la prima pornire. După o repornire a aplicației sau a PC-ului, telefonul se conectează pur și simplu din nou.
- Aplicația de telefon își ține asocierile în spațiul securizat al telefonului (Keystore / Keychain).
- **Adresă IP nouă?** Aplicația întreabă rețeaua de acasă de PC-ul ei (după un ID făcut din parola de asociere) și preia singură adresa nouă. iPhone: aplicațiile instalate prin sideload nu au voie să trimită această căutare – scrie o dată adresa nouă.

## Coduri de unică folosință (1.2.2)

- Aplicația nu mai trimite codul fix, ci un **cod de unică folosință de 8 cifre** (TOTP, RFC 6238, HMAC-SHA256), care se schimbă la fiecare 30 de secunde și este făcut din parola de asociere. Un cod prins de cineva nu mai valorează nimic după o jumătate de minut.
- O asociere nouă primește o **parolă aleatorie de 128 de caractere**. *🔑 Parolă pentru coduri de unică folosință …* face una nouă sau o ia pe a ta (16–128 de caractere vizibile). Schimbarea ei deconectează toate telefoanele – scanează din nou codul QR.
- Ceasurile telefonului și PC-ului pot diferi puțin; aplicația corectează singură asta. Pagina din browser folosește în continuare codul de asociere.

## Setările aplicației (1.2.2)

Pictograma rotiță din aplicație: **Ecran de pornire** – automat (direct la PC când este arătat doar unul), mereu prezentarea generală, PC-ul deschis ultima dată sau un PC fix. **PC-uri afișate** – ascunde PC-urile pe care nu le folosești; ele rămân asociate.

## Aplicația de telefon: direct la PC-ul principal (2.2.4)

- **Prezentarea generală poate fi oprită:** Oprită, aplicația se deschide mereu cu PC-ul tău principal, iar săgeata din stânga sus dispare. Celelalte PC-uri ale tale și „Adaugă PC” sunt atunci în fila Setări. O găsești sus în setările aplicației, la *Ecran de pornire*, și tot acolo se alege PC-ul principal.
- **Calea este arătată:** Sub numele PC-ului vezi acum cum este conectat telefonul: rețeaua de acasă, Tailscale sau Cloudflare.

## Aplicația de telefon: ping și jurnalul modificărilor (2.2.6)

- **Buton de ping:** În prezentarea generală, sub carduri. Apasă-l, așteaptă, și apar milisecundele pentru tot drumul de la telefon la PC și înapoi, împreună cu calea pe care a mers. O atingere a cardului arată ultimele măsurători, ce se măsoară și opțiunile.
- **Jurnalul modificărilor în aplicație:** Atinge versiunea aplicației în setări: fiecare versiune, cea mai nouă prima, în limba ta, cu căutare și semne pentru versiunea de pe telefon și de pe PC. O copie rămâne pe telefon, deci poate fi citit și fără internet.

## Aplicația de telefon: istoricul pingurilor (2.3.3)

- **Fiecare ping se păstrează:** PC-ul scrie fiecare măsurătoare în baza lui de date cache, iar telefonul încarcă istoricul de acolo, pe o zi, pe o săptămână sau tot. Un telefon nou sau o aplicație reinstalată arată imediat măsurătorile vechi. Pe PC poți opri asta sau poți seta cât se păstrează pingurile.
- **Două direcții:** De la telefon la PC cronometrează telefonul, de la PC la telefon PC-ul. Ambele sunt drumuri dus-întors, pentru că un timp doar dus ar avea nevoie de două ceasuri care se potrivesc la milisecundă.

## Aplicația de telefon: jurnalul ca mini-terminal (2.4.8)

- **Se încarcă precum într-un film cu hackeri:** Deschide *Jurnal* și jurnalul adevărat al PC-ului trece în goană rând cu rând. Fiecare rând de stare este măsurat: drumul până la PC, criptarea, cât de repede a răspuns PC-ul și câte dintre rânduri au ajuns, ca număr și în procente.
- **Rămâne live:** Rândurile noi apar singure jos. Derulează în sus ca să citești în liniște, iar o atingere te aduce înapoi la cel mai nou rând. Tot jurnalul poate fi copiat. După o repornire a programului, PC-ul arată și ultimele rânduri de dinainte.
- **Gata cu „gol” din greșeală:** Pagina spunea „Jurnalul este gol” chiar și când încă se încărca sau PC-ul nu răspundea. Acum spune ce se întâmplă și de ce. Pe iPhone, fundalul umple din nou toată lățimea.
- **Totul reglabil:** Viteză (sau niciun spectacol), o dată pe vizită sau de fiecare dată, verde, chihlimbar, alb sau culoarea aplicației, numărul de rânduri, mărimea literelor și trecerea pe rând nou.

### Jurnalul de pe telefon este live și oricât de lung vrei (2.7.4)

- **În timp real:** un rând nou apare pe telefon în clipa în care îl scrie PC-ul, și pe drum, prin cutia ta poștală Cloudflare. Până acum soseau la câteva secunde grămezi întregi de rânduri.
- **Câte rânduri vrei:** alege 100, 200, 500, 1000, 2000, 5000 sau tot ce este în fișierul-jurnal, chiar sus pe pagina jurnalului. Totul trece în goană, și chiar și un fișier uriaș ajunge repede pe ecran.
- **Tot fișierul-jurnal:** telefonul arată acum ce scrie PC-ul în fișierul lui de jurnal, nu doar rândurile din fereastra programului. Poți reveni la felul vechi și poți alege live, la fiecare 3, 5 sau 15 secunde, sau doar manual.
- **De ce ai nevoie:** PC și aplicație de telefon de la această versiune încolo. Cu un PC mai vechi, pagina caută rânduri noi la fiecare 3 secunde.

### Jurnalul nu se mai întrerupe la încărcare (2.8.3)

- **Sosește chiar totul:** cu „Toate”, jurnalul se putea opri după câteva mii de rânduri, pentru că un singur răspuns pierdut încheia toată încărcarea. Pe date mobile, printr-un VPN sau prin cutia ta poștală Cloudflare se întâmplă ușor. Acum aplicația întreabă singură din nou și continuă exact de la același rând, fără să lipsească ceva și fără nimic de două ori.
- **Se adaptează la linie:** porțiile cresc pe o conexiune rapidă și se micșorează pe una proastă. Dacă legătura lipsește mai mult timp, tot ce s-a încărcat rămâne, iar jurnalul continuă singur imediat ce revine sau cu „Continuă încărcarea”. Pentru asta trebuie să fie nouă doar aplicația de telefon.

## Spune-i PC-ului ce să facă: comenzi vocale în aplicația de telefon (3.1.1)

- **Spune sau scrie:** un buton cu microfon de pe prezentarea generală deschide pagina. Merg „Pornește Portal 2”, „Oprește totul” și „12 jocuri deodată”, iar PC-ul găsește jocul chiar dacă numele a fost înțeles doar pe jumătate.
- **Întâi se arată, apoi se face:** vezi ce s-a auzit și ce ar face PC-ul, și abia atingerea ta o pune în practică. Dacă vrei, se întâmplă după 3 secunde sau te întreabă doar când nu este sigur. Deblocarea realizărilor are nevoie mereu de o atingere separată.
- **Niciun serviciu nou, niciun cost:** ascultă recunoașterea vocală a telefonului, iar PC-ul tău înțelege propoziția, în 40 de limbi. Aplicația Android nu primește acces la microfon; iPhone-ul întreabă o dată.
- **iPhone: și cu Siri și Scurtături:** „Comandă pentru GAMING-PC” cere propoziția, repetă ce a înțeles și apoi o execută.

## Aplicația Android: reconstruită de la zero în aspectul Pixel (2.5.0)

- **Cărămizile Google:** Aplicația Android folosește acum cel mai nou design Google, Material 3 Expressive: culorile imaginii tale de fundal, numere mari, valuri de progres care se mișcă și coperți de joc adevărate. Arată și se mișcă precum aplicațiile unui telefon Pixel.
- **Totul este din nou acolo:** Fiecare pagină, mesaj și setare a venit cu noi, plus orele totale live cu două zecimale și un buton pentru setările rapide. Descărcarea scade de la 58 MB la sub 4 MB.
- **Asociază încă o dată:** Instaleaz-o peste aplicația veche și scanează din nou codul QR al PC-ului tău. Aplicația îți amintește. Pe PC nu se schimbă nimic. Android 17 întreabă și dacă aplicația are voie să vorbească cu dispozitive din rețeaua ta de acasă.
- **Două aplicații adevărate:** Ambele aplicații de telefon sunt acum scrise în limba telefonului lor, codul Flutter comun a dispărut. De aceea, fișierul suplimentar de iPhone pentru iOS mai vechi de 17 se încheie cu v2.4.9.

## Retrospectiva anului este acum și pe telefon (2.7.7)

- **Dosarul de personal al PC-ului tău, de răsfoit cu degetul:** copertă, fișă de pontaj, ture, sarcini, distincții și scrisoare de recomandare, cu aceleași numere ca în aplicația pentru PC. Și aici cade ștampila, iar tu o simți.
- **Cu Steam Replay:** numerele Steam stau lângă cele ale PC-ului tău. PC-ul întreabă Steam, așa că autentificarea ta rămâne pe PC.
- **Unde se găsește:** tot anul pe pagina „Bibliotecă”, iar în jurul Anului Nou chiar pe prima pagină a aplicației de telefon. Poți privi înapoi și la anii dinainte.
- **Alegerile tale de pe PC sunt valabile și aici:** numele ascunse, scrisoarea sobră și pagina cu Steam Replay sunt preluate. PC-ul și aplicația de telefon au nevoie de această versiune sau de una mai nouă.

## Panou de informare după o cădere de internet (2.5.1)

- **Panou de informare pe telefon:** Data viitoare când deschizi aplicația de telefon, un panou stă o dată deasupra ei: cât a lipsit PC-ul, ce a rulat mai departe și ce a ajuns. Un mesaj îți spune când PC-ul s-a întors și cum s-a încheiat comparația.

### Bifează căderile de internet, caută-le mai târziu și vezi toate adresele IP (2.8.5)

- **Bifat înseamnă dispărut:** nota despre o întrerupere are un buton „Marchează ca citit”. După aceea dispare din prezentarea generală, pe PC și pe fiecare telefon. Înainte rămânea o zi întreagă.
- **Istoricul întreruperilor:** PC-ul notează când a lipsit internetul, cât timp și dacă după aceea a ajuns totul la Steam. PC-ul și telefonul îl arată la „Internet și adrese IP”, cu numărul, timpul total și cea mai lungă. Cât se păstrează, dacă se numără și întreruperile scurte și dacă se notează deloc hotărăști tu (*Setări → Cache*).
- **Ce dispozitiv are ce IP:** aceeași pagină arată adresele PC-ului și ale telefoanelor tale: rețeaua de acasă, rețeaua mobilă, VPN și adresa pe care o vede internetul, cu țara ei. O atingere copiază una. Adresa de pe internet vine de la Cloudflare; asta se poate opri.
- **Cloudflare rămâne Cloudflare:** aplicația de telefon spunea uneori „rețeaua de acasă”, deși era conectată prin Cloudflare. Lua „încă necunoscut” drept „acasă”. Acum arată drumul pe care l-a urmat cu adevărat ultimul răspuns și nimic cât timp nu a fost niciunul.

### Fir de alarmă: cât lipsește, de ce și cum se repară (2.8.6)

- **Gata cu „ceva nu este în regulă”:** firul de alarmă numește fiecare joc afectat, cu orele din aplicație, orele de la Steam, decalajul dintre ele și de când nu mai numără Steam. Dedesubt stă cauza probabilă, de exemplu o întrerupere a internetului cu orele ei, pe PC și pe telefon.
- **Repară dintr-o atingere:** „Repornește jocul” încheie jocul, îl pornește din nou și recuperează timpul lipsă. Cu „Repară singur” aplicația face asta fără tine, cel mult de două ori pentru un joc; apoi spune ce altceva ajută. Ambele se pot opri, iar pagina arată ce s-a reparat și dacă Steam numără din nou.
- **Alarmă mai devreme:** o actualizare a aplicației nu mai ia așteptarea de la capăt. Pentru un joc care s-a încheiat deja ajung 30 de minute lipsă pentru alarmă, în loc de trei ore. Ambele limite sunt în setări.

## Aplicația Android se actualizează singură (2.5.2)

- **Actualizări de la sine (Android):** Aplicația caută o versiune nouă pe GitHub, o descarcă și o instalează. Permite-i o dată să instaleze aplicații; de la Android 12 încolo nu mai întreabă după aceea. Telefoanele mai vechi arată de fiecare dată întrebarea Android. Butonul pentru a o face pe loc este sus la „Ce este nou”.
- **Cum îți place:** Instalează singură, descarcă și întreabă, doar anunță sau oprit. La „Avansat”: cât de des caută, doar prin Wi-Fi, când are voie să instaleze, doar la încărcat.
- **Verificat înainte de instalare:** Aplicația compară suma de control a fișierului cu cea de la GitHub și semnătura lui cu propria ei semnătură. Un fișier care nu se potrivește este șters.
- **iPhone:** Apple nu lasă o aplicație instalată de pe un calculator să se înlocuiască singură. Aplicația spune când există o versiune nouă și te duce la fișier.

## Aplicația Android: înapoi la o versiune mai veche și un nume nou (2.7.5)

- **Înapoi la o versiune mai veche:** deschide o versiune mai veche în jurnalul modificărilor din aplicația Android și atinge „Revino la …”. Un avertisment spune ce poate merge prost și ce pierzi. „Continuă” rămâne blocat 10 secunde. Aplicația verifică fișierul de pe GitHub înainte să îl folosească.
- **De la v2.7.5 încolo rămâne totul:** aceste versiuni se înlocuiesc una pe alta în ambele direcții, cu PC-urile asociate, setările și mesajele tale. Aplicația își notează întâi setările și completează la întoarcere ce a lăsat să cadă versiunea veche.
- **Mai vechi decât v2.7.5:** Android permite asta doar după dezinstalare, iar dezinstalarea șterge PC-urile asociate, setările și mesajele de pe telefon. Aplicația pune fișierul verificat în „Descărcări” și arată cei trei pași rămași. Pe PC nu se schimbă nimic.
- **Actualizările automate după aceea:** implicit, aplicația doar îți spune despre versiuni noi, ca să nu urce singură la loc. Alegi asta la *Setările aplicației → Actualizările aplicației → Avansat*.
- **Nume nou:** aplicația de telefon se numește acum *SIA: Remote Control* pe Android și iPhone, pe scurt *SIA Remote* sub pictogramă. SIA vine de la Steam Idle Automation. PC-urile asociate rămân. Pe iPhone nu există drumul înapoi, pentru că Apple nu îl permite.

## Android: un widget pentru ecranul principal (3.1.0)

- **PC-ul tău pe ecranul principal:** widgetul arată progresul, timpul rămas și jocurile care rulează cu coperțile lor, care se umplu de culoare pe măsură ce se apropie de obiectiv. Se adaptează la mărimea lui, de la o fâșie îngustă la o listă întreagă. O atingere deschide pagina potrivită sau jocul, un buton întreabă din nou, altul pornește sau oprește. Realizările le poate doar opri, pentru că aplicația întreabă înainte să deblocheze vreuna.
- **Fiecare widget cu setările lui:** ce PC, timp de joc, realizări, Pachete gratuite sau totul dintr-o privire, luminos sau întunecat, transparență, mărimea textului, numărul și ordinea jocurilor și multe altele. Adaugă-l în setările aplicației sau ținând apăsat un loc liber de pe ecranul principal; de la Android 12 îl schimbi ținând apăsat pe widget.
- **Blând cu bateria, și departe de casă:** întreabă la fiecare 30 de minute (reglabil sau doar la atingere), face pauză când bateria este descărcată și funcționează și prin cutia ta poștală Cloudflare. Cât timp aplicația este deschisă sau „Anunță imediat” este pornit, pur și simplu ascultă și el. Dacă PC-ul nu poate fi contactat, ultimele numere rămân, cu ora lor. În demo arată doar PC-ul inventat.
- **Android: „Arată copertele jocurilor” se poate opri:** atunci nici aplicația, nici widgetul nu mai încarcă imagini de la Steam. Politica de confidențialitate promitea deja acest comutator, dar până acum îl avea doar aplicația pentru iPhone.

## iPhone: widgetul ajunge din urmă Android (3.1.3)

- **Versiune mare, timp rămas și butoane:** widgetul există acum și în mărimea mare, iar pe iPad și foarte mare, cu o listă a jocurilor care rulează, ale căror coperți se umplu de culoare. Arată timpul rămas. Un buton întreabă din nou, altul pornește sau oprește, ambele fără să deschizi aplicația. Realizările se pot doar opri de acolo, pentru că aplicația întreabă înainte să deblocheze vreuna.
- **Fiecare widget cu setările lui:** ține-l apăsat și alege „Editați widgetul”. Ce PC, ce zonă sau totul dintr-o privire, luminos sau întunecat, culoare, mărimea textului, numărul și ordinea jocurilor, cât de des întreabă și multe altele.
- **Întreabă singur PC-ul:** la fiecare 30 de minute dacă nu alegi altceva, și prin cutia ta poștală Cloudflare. În modul consum redus face pauză. Dacă PC-ul nu poate fi contactat, ultimele numere rămân, cu ora lor.
- **Un widget gol spune de ce:** o atingere duce la o pagină nouă din aplicație, cu motivul, instrucțiuni și o previzualizare. Fișierul pentru iPhone numește acum sertarul pe care îl împart aplicația și widgeturile, ca AltStore și SideStore să îl poată configura. Cu Sideloadly și un Apple ID gratuit, widgetul va rămâne probabil gol în continuare.

## Setările telefonului într-o ordine nouă, la fel peste tot de la început (3.1.5)

- **Toate setările PC-ului într-un singur loc:** chiar jos, pe pagina PC-ului din aplicația de telefon, este acum o intrare „Toate setările PC-ului”. Cuprinde și pagina de design a PC-ului, iar multe butoane funcționează și de acolo, de exemplu o verificare nouă sau un mesaj de test. Ce merge doar pe PC, cum ar fi introducerea cheilor, autentificarea și ștergerea, este numit acolo în loc să lipsească pur și simplu.
- **Aceleași setări peste tot, pornit de la început:** chiar deasupra alegi dacă se împart și ce anume. PC-ul tău și telefoanele lui se pun acum singure de acord. Telefonul spune asta o dată, iar o atingere anulează și îi aduce înapoi setările proprii. Cine a spus nu înainte este lăsat în pace.
- **Comutator nou pe PC:** „Include telefoanele în sincronizare” în setările telecomenzii de pe telefon, pornit de la început. Telefoanele care nu au voie să schimbe setări sunt lăsate deoparte.
- **Tot nu se împart niciodată:** designul, culorile și tot ce este secret. Setările prin care un telefon s-ar putea bloca singur pe dinafară se schimbă în continuare doar pe PC.

## Aplicațiile Android și iPhone la egalitate (3.1.4)

- **Android, fără să deschizi aplicația:** progresul live se poate limita la timp de joc, realizări sau pachete gratuite, oprește totul cu un buton și arată o numărătoare inversă până la următorul joc care se termină. Dacă ții apăsat pe pictograma aplicației, primești stare, timp de joc, pachete gratuite și oprire.
- **Android, în aplicație:** pornește și oprește un joc direct din listă, distribuie-i pagina din magazin, filtrează-i realizările și vezi când le-ai deblocat. Setări noi: cât de des se reîmprospătează numerele, o întrebare înainte de oprire, vibrații și o previzualizare ascunsă în comutatorul de aplicații (Android 13 și mai nou).
- **iPhone:** listele se încarcă singure mai departe când ajungi la capăt. Dacă iOS blochează camera sau notificările, aplicația spune acum asta și duce la setarea potrivită în loc să arate o imagine neagră sau nimic.
- **La pas:** aceste setări călătoresc acum între Android și iPhone, inclusiv ce ore contează în clasament. Culorile și designul rămân separate pe fiecare dispozitiv. Ce permite doar un sistem rămâne acolo, de exemplu actualizarea de sine pe Android.

## Un buton Salvează în loc să se schimbe totul imediat (3.1.6)

- **Buton de salvare:** setările care reconstruiesc lista care rulează (minute pe joc, țintă, ordine, excluderi și altele) așteaptă acum până apeși „Salvează”. Salvarea oprește toate jocurile care rulează și pornește din nou cu setările noi. Timpul cât au rulat contează.
- **Android și iPhone:** aceleași setări au acolo același buton. Mai multe modificări pleacă împreună spre PC.

## Compară realizările (3.2.6)

- **Și pe Android și iPhone:** „Compară realizările” pe pagina de statistici a aplicației și pe pagina fiecărui joc: clasamentul, un prieten și fiecare realizare a unui joc cu data ei. Tu hotărăști pe PC ce telefoane au voie să le vadă (`remote_friend_achievements`): ca la ore, toate, cele cu „Control”, doar telefoanele de administrator sau niciunul. Totul călătorește criptat, iar telefonul nu păstrează nimic.

## Toată aplicația de telefon în timp real (3.7.1)

- **Ce se întâmplă pe PC este imediat pe telefon:** fiecare pagină care arată ceva de pe PC-ul tău se actualizează singură, până la o dată pe secundă. Este valabil pentru prezentarea generală, liste, statistici, descărcări și toate celelalte. Până acum fiecare pagină întreba din nou la câteva secunde.
- **Călătorește doar ce s-a schimbat:** PC-ul așteaptă până când ceva este altfel și trimite apoi doar acea parte. Cât timp nu se întâmplă nimic, nu se trimite aproape nimic.
- **Gratuit și pe drum:** prin cutia ta poștală Cloudflare, aplicația ține acum o linie deschisă cât timp te uiți la ea. Cloudflare socotește douăzeci de mesaje pe ea drept o cerere. Numără și PC-ul: după multe ore într-o zi trimite mai rar, la fiecare 5 și mai târziu la fiecare 30 de secunde, ca limita gratuită să ajungă.
- **Configurează-ți cutia poștală încă o dată:** linia deschisă are nevoie de versiunea ei nouă. PC-ul îți spune, sunt câteva clicuri și niciun telefon nu trebuie asociat din nou. Până atunci, pe drum aplicația întreabă la câteva secunde, ca înainte.
- **Android și iPhone:** ambele aplicații pot asta. În setările aplicației, „Actualizare în timp real” oferă „Mereu”, „Doar pe drumul direct” și „Oprit”. Pe un iPhone real încă nu a fost încercat.

## O seară de jocuri cu prietenii de pe Steam (3.6.7)

- **Pe Android și iPhone:** aceleași grupuri, filtre și tragere la sorți, și în demo. Tu hotărăști pe PC ce telefoane au voie să le vadă (`remote_night`): ca la ore, toate, cele cu „Control”, doar telefoanele de administrator sau niciunul. Numele călătoresc criptat, iar telefonul nu păstrează nimic.
- Numele prietenilor tăi și jocurile pe care le au merg atunci de pe acest PC pe telefon, mereu pe linia criptată. Steam le arată oricum tuturor, iar telefonul nu stochează nimic din ele.

## Compară-ți timpul de joc cu prietenii și pe telefon (3.2.1)

- **Android și iPhone:** comparația cu prietenii tăi de pe Steam se deschide acum de pe pagina de statistici a aplicației: locul tău, cine este imediat peste și sub tine, toți în ordine și fiecare joc alături de prietenul care l-a jucat cel mai mult. Toate orele sau ultimele două săptămâni, cu căutare.
- **Un prieten:** atinge un nume ca să vezi alături fiecare joc pe care îl aveți amândoi, toate sau doar cele în care unul dintre voi este în față. „Citește din nou” întreabă iar Steam, prin PC.
- **Numele rămân în mâinile tale:** ajung doar pe telefoane asociate și doar pe linia criptată, iar telefonul nu păstrează nimic. Ce telefoane au voie să le vadă se stabilește pe PC: toate, cele cu „Control”, doar telefoanele de administrator sau niciunul (`remote_friends`).

## Ambii timpi pe telefon: pentru jocurile pe care le ai acum și cu toate pachetele gratuite (3.7.2)

- **Pauza dintre reprize, spusă cinstit:** cât timp rulează Pachete gratuite, pagina Timp de joc de pe telefon arată doi timpi, fiecare cu procentul lui, la fel pe Android și pe iPhone: până când jocurile pe care le ai acum sunt gata și până când este gata tot ce mai aduce Pachete gratuite. Dedesubt scrie câte pachete mai urmează și când ar trebui să fie totul terminat. Și pagina din browser arată asta.
- **O singură estimare pentru toate:** aplicația pentru PC, telefoanele și pagina din browser calculează acum cu aceleași numere. Până acum telefoanele nu știau că Pachete gratuite tot adaugă jocuri sau că realizările iau locuri de la timpul de joc.

## Autentificarea Steam cu telefonul funcționează din nou, cu un avertisment înainte să expire (3.7.3)

- **Steam vrea să vadă cu ochii lui:** aplicația Steam nu mai acceptă un link de autentificare deschis de altă aplicație, insistă să scaneze. Așa că PC-ul arată acum codul QR mare, în fața a toate, iar aplicația de telefon duce la scanerul Steam, la fel pe Android și pe iPhone. Dacă aplicația Steam este pe un al doilea dispozitiv, telefonul poate arăta el codul.
- **Avertizat înainte să se stingă lumina:** dacă autentificarea nu se mai poate reînnoi singură, de exemplu după un Windows nou, PC-ul și telefonul spun asta cât încă funcționează, cu orele rămase. Până acum se oprea pur și simplu o zi mai târziu. Ambele pot fi oprite.

## Timpul de joc se construiește din blocuri, pe propria pagină (3.1.7)

- **Blocuri în locul unei liste lungi de setări:** ce rulează, cât timp și în ce ordine se stabilește acum chiar pe pagina Timp de joc. Un plan este făcut din blocuri care rulează unul după altul, de exemplu: întâi jocurile plătite până la 36 până la 384 de ore, apoi fiecare joc gratuit până la 10 ore. Poți păstra mai multe planuri și comuta între ele.
- **Android și iPhone:** aceleași blocuri se deschid de pe pagina Timp de joc a aplicației.

## Paznicul cartonașelor (3.3.1)

- **Și pe Android și iPhone:** pagina cartonașelor de schimb spune când s-a uitat PC-ul ultima dată, când se uită din nou și de ce așteaptă. Sunt acolo și toate setările.

## Urmărește și salvează modurile tale din Atelier (3.5.9)

- **Pe Android și iPhone:** aceeași listă cu căutare și filtre, și în demo. De acolo poți porni o verificare nouă sau o copiere; fișierele rămân mereu pe PC, iar folderele nu se trimit niciodată.
- Telefoanele văd modurile cu starea și mărimea lor, niciodată un folder de pe acest PC. Copiile ajung mereu pe PC. Jocurile ascunse rămân ascunse.

## Programe care pornesc și se încheie odată cu jocurile tale (3.5.8)

- **Pe Android și iPhone:** vezi ce programe sunt deschise și ce s-a întâmplat ultima dată, și în demo, și poți activa sau dezactiva fiecare. Un telefon nu poate nici adăuga, nici porni un program și nu vede niciodată un fișier sau un folder.
- Telefonul vede numele programelor, dacă sunt deschise și ce s-a întâmplat ultima dată, niciodată un fișier sau folder. Telefoanele cu drept de control pot activa sau dezactiva un program. Nu pot nici să adauge, nici să pornească unul.

## Jocurile tale din alte magazine, comparate cu Steam (3.5.6)

- **Pe Android și iPhone:** aceeași listă cu căutare și filtre, și în demo. Folderele nu se trimit niciodată, jocurile ascunse rămân pe dinafară, iar tu hotărăști ce telefoane au voie să o vadă.
- Telefonul primește numele, magazinele, dacă un joc este instalat, orele tale și potrivirea cu Steam. Nu primește niciodată un folder. Jocurile ascunse rămân pe dinafară.

## Notițe, note și stări proprii pentru fiecare joc (3.5.5)

- **Pe Android și iPhone:** citește, scrie, dă note și fixează de pe canapea, și în demo. Dacă între timp notița a fost schimbată pe PC, nu se suprascrie nimic, ci ești anunțat. Telefonul nu păstrează nicio copie, iar tu hotărăști ce telefoane au voie să vadă notițele.
- Telefonul primește tot ce ai scris, notele tale, stările și orele, mereu criptat. Nu păstrează nimic din ele. Telefoanele care au voie să controleze pot și scrie. Jocurile ascunse rămân pe dinafară.

## Vezi salvările din Steam Cloud și copiază-le pe PC (3.5.3)

- **Pe Android și iPhone:** aceeași listă cu căutare și filtru, și în demo, și un buton care pune PC-ul să copieze un joc sau pe toate. Copiile ajung mereu pe PC, iar telefonul nu vede nume de fișiere.
- Telefoanele văd jocurile cu numărul și dimensiunea fișierelor, niciodată numele sau conținutul lor. Copiile merg mereu pe PC. Jocurile ascunse rămân afară.

## Câți oameni joacă jocurile tale chiar acum (3.5.2)

- **Pe Android și iPhone:** aceeași listă cu căutare și filtru, și în demo. Jocurile ascunse rămân pe dinafară.
- Telefonul primește numele jocurilor tale, câți oameni le joacă și orele tale. Jocurile ascunse rămân pe dinafară.

## Vezi, schimbă și recuperează opțiunile de lansare ale tuturor jocurilor tale (3.5.0)

- **Pe Android și iPhone, doar de citit:** o opțiune de lansare poate porni orice program, așa că niciun telefon nu poate schimba una. Parolele și cheile din ele sunt acoperite înainte ca PC-ul să le trimită.
- Doar de citit: opțiunile de lansare pot porni orice program, așa că se schimbă numai pe PC. Parolele și cheile din ele sunt acoperite cu negru, jocurile ascunse rămân pe dinafară.

## Vezi ce DLC-uri le lipsesc jocurilor tale și cât costă (3.4.9)

- **Și pe Android și iPhone:** pagina „DLC-urile jocurilor tale” din bibliotecă arată aceleași liste. Telefonul nu păstrează nimic.
- Telefonul primește numele și prețurile DLC-urilor lipsă și câte DLC-uri ai la fiecare joc. Jocurile ascunse rămân afară.

## Vezi care dintre jocurile tale nu mai pot fi cumpărate (3.4.7)

- **Și pe Android și iPhone:** pagina „Nu mai sunt de vânzare” din bibliotecă arată aceeași listă. Telefonul nu păstrează nimic.
- Telefonul primește numele acestor jocuri, de când au dispărut și orele tale în ele, la cerere și pe cele din lista ta de dorințe. Jocurile ascunse rămân pe dinafară.

## Descărcările Steam dintr-o privire (3.4.6)

- **Și pe Android și iPhone:** pagina „Descărcări Steam” din bibliotecă arată același lucru. Un telefon care are voie să controleze poate pune idle-ul să facă loc sau să continue. Telefonul nu păstrează nimic.
- Telefonul primește numele și dimensiunile a ceea ce descarcă și a descărcat Steam, viteza și dacă idle-ul face loc. Niciun folder. Un telefon cu drept de control poate pune idle-ul să facă loc sau să continue.

## Scapă de mormanul rușinii (3.4.4)

- **Și pe Android și iPhone:** pagina „Mormanul rușinii” din bibliotecă arată aceleași liste. Un telefon care are voie să controleze poate stabili și starea unui joc. Telefonul nu păstrează nimic.
- Telefonul primește numele jocurilor tale cu starea lor, orele tale proprii, timpul de parcurgere și când ai jucat ultima dată cu adevărat. Poate și să seteze starea unui joc.

## O vitrină cu cele mai rare realizări ale tale (3.4.3)

- **Și pe Android și iPhone:** pagina „Vitrină cu trofee” din bibliotecă arată aceleași liste și comutatorul. Telefonul nu păstrează nimic.
- Telefonul primește numele celor mai rare realizări ale tale cu jocurile lor, punctele și totalurile. Jocurile ascunse rămân pe dinafară.

## Un jurnal a ceea ce ai jucat cu adevărat (3.4.1)

- **Și pe Android și iPhone:** pagina „Jurnal de joc” din bibliotecă arată aceleași liste. Telefonul nu păstrează nimic din ele și nu poate șterge nimic.
- Telefonul primește când ai jucat ce joc și cât timp, plus orele reale ale bibliotecii. De pe telefon nu se poate schimba sau șterge nimic.

## Ce jocuri pot pleca atunci când o unitate este plină (3.4.0)

- **Și pe Android și iPhone:** pagina „Fă loc” din bibliotecă arată fiecare unitate și aceeași listă. Telefoanele care au voie să controleze PC-ul pot proteja un joc. De pe telefon nu se poate dezinstala nimic.
- Telefonul primește numele scurt al fiecărei unități, spațiul ei liber și numele, mărimea, orele proprii, ultimul joc și vechimea copiei de siguranță a salvării pentru fiecare joc. Fără foldere. De pe telefon nu se poate dezinstala nimic.

## Capturi de ecran copiate automat în propriul tău folder (3.3.8)

- **Și pe Android și iPhone:** pagina „Capturi de ecran” din bibliotecă arată câte imagini are fiecare joc și câte au o copie. Telefoanele care au voie să controleze PC-ul pot cere copierea celor noi. Previzualizările mici de pe telefon sunt oprite până le permiți pe PC, pentru că în capturi se pot vedea chaturi sau nume.
- La acele telefoane ajung doar numele jocurilor, numerele, datele și mărimile. Un telefon care are voie să controleze poate și porni copierea imaginilor noi.
- Oprit până îl pornești tu, pentru că în capturi se pot vedea conversații sau nume. Se trimite doar previzualizarea mică de la Steam, lată de circa 200 de pixeli, prin conexiunea criptată și doar când deschizi un joc în aplicație. Telefonul nu o păstrează.

## Verificarea Steam observă când Steam schimbă ceva (3.3.7)

- **Și pe Android și iPhone:** pagina „Verificare Steam” din bibliotecă arată fiecare rând, întâi ce are nevoie de atenție. Telefoanele care au voie să controleze PC-ul pot porni o verificare. Pe PC alegi ce telefoane o văd.
- Pagina arată doar ce răspunsuri sunt cum trebuie, niciodată ce scrie în ele.

## Nivelul tău Steam și cel mai ieftin drum în sus (3.3.5)

- **Și pe Android și iPhone:** pagina „Nivel Steam” din bibliotecă arată nivelul, obiectivul și lista. Telefoanele care au voie să controleze PC-ul îl pot pune să întrebe din nou Steam și să caute seturi mai ieftine. Pe PC alegi ce telefoane o văd.
- La acele telefoane ajung nivelul tău, XP-ul tău și insignele de pe drumul cel mai ieftin. Un telefon care are voie să controleze poate și pune PC-ul să întrebe din nou Steam.

## Salvări puse singure la adăpost (3.3.4)

- **Și pe Android și iPhone:** pagina „Salvări” din bibliotecă arată ce jocuri au copii de siguranță, de când și cât de mari. Telefoanele care au voie să controleze PC-ul pot porni acolo o copie. Niciun fișier nu ajunge vreodată pe telefon, iar copiile se pun la loc doar pe PC.
- La acele telefoane ajung doar numele jocurilor și data și mărimea copiilor, niciodată un fișier. Un telefon care are voie să controleze poate și porni o copie.

## Prețuri dorite pentru lista ta de dorințe (3.3.3)

- **Și pe Android și iPhone:** pagina „Listă de dorințe și alarmă de oferte” din bibliotecă arată prețurile, cele mai mici prețuri și când se termină o ofertă, cu căutare și filtre. Telefoanele care au voie să controleze PC-ul pot stabili acolo prețuri dorite. Pe PC alegi ce telefoane văd lista, iar telefonul nu păstrează nimic.
- Lista, prețurile ei și dorințele tale merg atunci de la acest PC la acele telefoane, doar prin conexiunea criptată. Ca să schimbi o dorință este nevoie de un telefon care are voie să controleze.

## Cumpără cartonașele lipsă (3.2.7)

- **Și pe Android și iPhone:** „Cumpără cartonașele lipsă” în statistici și pe pagina cartonașelor de schimb. Socotelile le face PC-ul, telefonul deschide pagina Steam în browserul lui, unde trebuie să fii autentificat.
- Verifică prețurile pe Steam și apasă butonul acolo. Steam plasează ordine de cumpărare și are nevoie de destui bani în Portofelul Steam. Cartonașele cumpărate nu pot fi vândute sau schimbate timp de o săptămână. Ordinele de cumpărare încă deschise nu sunt socotite aici.
- **Toate, nu doar primele zece:** PC-ul citește acum treptat prețurile tuturor seturilor potrivite, fie că telefonul este deschis sau nu. Întreabă Steam destul de încet, așa că o listă lungă durează câteva ore. După o repornire continuă de unde a rămas. (3.9.8)
- **Un preț vechi rămâne vizibil, cu data lui:** înainte dispărea după șase ore și devenea din nou „preț necunoscut”. Coșul tot nu este umplut niciodată după prețuri vechi; PC-ul întreabă mai întâi din nou Steam. (3.9.8)
- **Vezi cât a ajuns:** PC-ul și telefonul arată, de exemplu, „120 din 507” și spun de ce lipsește încă un preț. (3.9.8)
- **Întâi ce este deja început:** lista arată acum doar ce îi lipsește următoarei insigne din fiecare set, așa că din 22 de cartonașe pe set rămân doar câteva. Calculul până la nivelul de insignă ales este la o atingere distanță. (4.0.1)
- **Sortează cum vrei:** cele mai puține cartonașe lipsă, cele mai ieftine, cele mai jucate sau după nume, acum și pe telefon. (4.0.1)
- **Ce aduce:** pagina spune câte insigne și cam câți bani cere următorul nivel Steam și câte XP dau împreună toate seturile deschise. Seturile complete și cartonașele care mai pot pica gratuit sunt numărate separat. (4.0.1)

## Invizibil pentru prieteni (3.2.9)

- **Și pe Android și iPhone:** paginile pentru timp de joc și realizări arată dacă ești ascuns, iar „Arată-mă acum” sau „Ascunde-mă din nou” schimbă asta pentru această rulare. Și toate setările sunt pe telefon.
- Cât timp jocurile sunt în idle, Steam te arată prietenilor ca offline. Apoi revine starea ta veche. În profilul tău nu se schimbă nimic: orele și jocurile jucate recent rămân vizibile acolo, după cum permit setările tale de confidențialitate.

## Prețuri plătite (3.3.0)

- **Și pe Android și iPhone:** pagina „Prețuri plătite” din bibliotecă arată sume, cumpărături și termene, cu căutare și filtre. O văd doar telefoanele de administrator dacă nu alegi altceva pe PC, iar telefonul nu păstrează nimic.
- Ce ai cumpărat și cât a costat ajunge atunci de pe acest PC la acele telefoane, doar prin conexiunea criptată. Nu se citesc și nu se trimit date de plată.

## Vinde tot inventarul în ritmul tău (3.2.5)

- **Android și iPhone:** cât timp PC-ul vinde, pagina de pornire arată același lucru, cu pauză, oprire și ritm. Telefonul nu începe niciodată o vânzare și nu confirmă niciodată una.
- **Ca Steam Guard să țină pasul:** dacă vrei, fă o pauză mai lungă după un număr de obiecte, așteaptă cât timp prea multe oferte sunt încă neconfirmate și alege ordinea (ca în listă, întâi cele mai scumpe sau cele mai ieftine, joc cu joc). Confirmarea rămâne la tine, în aplicația Steam.

## Ascunde jocuri individuale în fiecare listă (3.2.2)

- **Android și iPhone:** atinge un joc, apoi „Ascunde jocul”. Pagina *Liste* arată câte sunt ascunse și aduce înapoi unul sau pe toate.
- **Merge mai departe:** un joc ascuns rămâne în idle și contează în continuare la totaluri. Asta este diferența față de lista de excluderi, care oprește un joc, dar îl arată în continuare.

## Aplicația Android: încearc-o fără PC (2.9.0)

- **Demo:** *Încearcă demo-ul* de pe pagina de pornire goală (sau de jos, din setările aplicației) deschide un PC inventat cu jocuri inventate. Fiecare pagină se poate deschide și folosi, nu se trimite nimic. Aplicația pentru iPhone are asta de o vreme.
- **Ce face aplicația, într-un singur loc:** jos, în setările aplicației, găsești acum la ce folosește aplicația, ce spun regulile Steam despre asta, politica de confidențialitate și codul sursă.
- **Gata pentru Google Play:** fiecare lansare conține acum și fișierul pentru magazin (`Google-Play.aab`). Aplicația din el nu are actualizator propriu, pentru că acolo face asta Google Play. Aplicația de pe GitHub se actualizează singură în continuare, ca înainte.
- **În demo vezi doar demo-ul:** cât timp este deschis, notificările, mesajul permanent, dala și widgeturile sunt doar despre PC-ul inventat. PC-ul tău real rămâne în idle, dar telefonul nu anunță nimic despre el. Când ieși din demo, revine singur, iar timpul petrecut în demo nu contează ca întrerupere. Dacă lași demo-ul deschis și pui telefonul deoparte, PC-ul tău anunță din nou după circa o oră. (2.9.9)
- **Android: „Progres live” dispare imediat:** progresul din bara de stare rămânea până la patru minute după ce îl opreai, pentru că telefonul încă aștepta un răspuns de la PC. Acum dispare pe loc și nu se întoarce, nici după ce oprești și pornești notificările. Mesajul mic și silențios ține de „Anunță imediat”; Android îl cere cât timp linia este deschisă. (2.9.9)

## Gestionează telefoanele: fiecare cu cheia și drepturile lui (2.5.7)

- **Fiecare telefon separat:** *Setări → Telecomanda de pe telefon* arată toate telefoanele asociate cu nume, dispozitiv, când au fost văzute ultima dată și pe ce cale. Fiecare poate fi redenumit și deconectat singur, celelalte rămân asociate.
- **Drepturi:** Doar privește, Control sau Administrator pentru fiecare telefon. Doar un telefon administrator le poate gestiona pe celelalte. PC-ul verifică drepturile la fiecare cerere în parte; aplicația doar ascunde ce nu este permis.
- **Deconectat înseamnă afară, și pe drum:** Fiecare telefon are acum o cheie proprie către PC și către cutia poștală Cloudflare. Până acum, un cod nou nu închidea cutia poștală pentru telefoanele vechi. PC-ul te roagă să configurezi încă o dată o cutie poștală mai veche; telefoanele nu observă nimic.
- **Fără o nouă asociere:** Telefoanele deja asociate merg mai departe ca înainte și își iau singure cheia cu aplicația nouă. Un telefon care a fost deconectat o spune prietenos și îți propune să îl asociezi din nou.
- **Și fără fereastră:** `steam-idle phones` face același lucru în linia de comandă, iar un telefon administrator îl face în aplicația de telefon.

## Setările programului pe telefon (2.9.8)

- **Aproape fiecare comutator, număr și alegere din programul de pe PC este acum pe telefon:** la *Setări → Setările programului*, cu aceleași pagini ca în fereastră. Ce schimbi se aplică imediat pe PC, acasă și pe drum.
- **Găsești în loc să derulezi:** o căutare trece prin toate paginile. Fiecare setare arată ce face și ce este recomandat, iar o atingere aduce înapoi recomandarea.
- **Tu hotărăști cine are voie:** telefoanele cu „Doar privește” doar se uită. *Telefoanele cu „Control” au voie să schimbe setările programului* se poate opri. Paginile despre acces, autentificări și alte servicii au nevoie mereu de un telefon de administrator.
- **Rămân doar pe PC:** tabelele, autentificările, butoanele, designul și câteva lucruri care te-ar putea lăsa pe dinafară. Parolele și cheile nu călătoresc niciodată, telefonul vede doar dacă este una salvată. Restul urmează pas cu pas.

## Numele acestui dispozitiv (2.7.3)

- **Gata cu „iPhone” fără nume:** PC-ul arată acum singur modelul exact, de exemplu „iPhone 17 Pro”. Telefoanele deja asociate îl anunță data viitoare când ajung la PC, nimeni nu trebuie să asocieze din nou.
- **Numele din setările iPhone-ului:** Apple îl ascunde de aplicații. Aplicația Scurtături are voie să îl citească și să îl dea mai departe: *Setări → Numele acestui dispozitiv* din aplicația de telefon arată cei patru pași. Cu o automatizare rămâne singur la zi.
- **Sau un nume ales de tine:** în același loc poți scrie unul sau poți arăta mereu modelul. Un nume dat pe PC are întâietate.

### Telefoanele Android își arată modelul (2.8.7)

- **„Galaxy S24 Ultra” în loc de „SM-S928B”:** în lista telefoanelor, un telefon Android apare acum singur cu numele de model sub care se vinde. Aplicația aduce cu ea peste 12.000 de telefoane și tablete din lista publică de dispozitive a Google, nimic nu se caută online.
- **Tu hotărăști:** *Setările aplicației → Numele acestui dispozitiv* oferă modelul (recomandat), numele din setările Android sau unul al tău. Un nume dat pe PC are întâietate.
- **Producătorul în față, dacă vrei:** un comutator nou face din „Pixel 8” „Google Pixel 8” și din „iPhone 17 Pro” „Apple iPhone 17 Pro”. Există pe Android și pe iPhone și la început este oprit.
- **Fără o nouă asociere:** telefoanele deja asociate îl raportează data viitoare când ajung la PC. De acum raportează și un nume nou sau o versiune nouă de Android.
- **iPhone: comutatorul pentru producător la vedere:** „Arată producătorul înaintea modelului” este acum direct în *Setările aplicației*, nu doar în spatele „Numele acestui dispozitiv”. Când telefonul tău poartă un nume propriu, comutatorul spune că momentan nu schimbă nimic. O spune și Android. (2.9.3)

## Mesagerie între PC și telefoane, criptată de la un capăt la altul (2.5.8)

- **Scrieți-vă unul altuia:** Pagina nouă *Mesagerie* trimite mesaje de pe PC pe un telefon și înapoi. Cu mai multe telefoane există discuții în doi și grupuri, și de la telefon la telefon. Acasă prin Wi-Fi, pe drum prin propria ta cutie poștală Cloudflare.
- **Criptată de la un capăt la altul:** Dispozitivul care trimite sigilează fiecare mesaj și doar cele care primesc îl pot deschide. Nici Cloudflare și nici, între două telefoane, PC-ul de la mijloc nu îl pot citi. Cheile vechi sunt aruncate regulat, iar un telefon deconectat nu mai primește mesaje noi.
- **Strict secret:** Acoperă mesajele până le atinge cineva, lasă-le să se autodistrugă după citire, compară un număr de siguranță din 60 de cifre sau distruge totul cu un singur buton.
- **Tu hotărăști:** Ce dezvăluie o notificare, dacă ceilalți văd că ai citit ceva, cât rămân mesajele și cât de des se schimbă cheile. În aplicație, „Ce este protejat” spune ce este sigur și ce nu.

**Ce este protejat**

- Fiecare mesaj este sigilat pe dispozitivul care trimite și se deschide doar pe cele care primesc (HPKE cu X25519 și AES-256, semnat cu Ed25519). Nici Cloudflare nu îl poate citi, nici, între două telefoane, PC-ul de la mijloc.
- PC-ul vede cine cui scrie, când și cam cât. Cloudflare vede doar că trece ceva.
- Cheile scrisorilor sunt înlocuite regulat și aruncate. Ce înregistrează cineva azi nu mai poate fi deschis peste câteva săptămâni, nici măcar cu un dispozitiv furat.
- Neprotejate: un dispozitiv deblocat sau infectat, capturile de ecran, cineva care se uită peste umărul tău. Până compari numărul de siguranță, prima cheie este luată pe încredere. Viitoarele calculatoare cuantice ar putea deschide scrisori înregistrate.
- Cu aceleași setări pe toate dispozitivele, cele care participă își spun unul altuia setările, sigilate ca orice mesaj. Nimeni nu participă fără un da pe dispozitivul însuși. Cine participă poate schimba setările și pentru ceilalți, de exemplu când se șterg mesajele vechi.
- Niciun expert din afară nu a verificat această mesagerie. Pentru coduri de lansare adevărate folosește în continuare telefonul roșu.

**Mesagerie: aceleași setări pe toate dispozitivele (2.9.5)**

- **Un comutator, și toate dispozitivele sunt de acord:** pornește „Aceleași setări pe toate dispozitivele” în setările mesageriei. Schimbi ceva pe un dispozitiv, de exemplu cât rămân mesajele, și se schimbă pe PC și pe fiecare telefon care participă, atât la chaturile în doi, cât și la grupuri.
- **Întrebat o dată, apoi niciodată:** fiecare alt dispozitiv arată întrebarea o dată și nimic nu se schimbă acolo înainte să spui da. După aceea merge singur, și pe drum. Un dispozitiv care era oprit recuperează data viitoare când este online.
- **Și grupurile:** poți redenumi un grup și poți schimba cine este în el de pe orice dispozitiv care participă, nu doar de pe cel care l-a creat.
- **Tu hotărăști ce se împarte:** la „Ce împarte acest dispozitiv cu celelalte” fiecare dispozitiv poate păstra pentru sine anumite setări sau se poate retrage oricând. Setările călătoresc sigilate, ca orice mesaj. Toate dispozitivele au nevoie de această versiune.

**Aceleași setări pe toate dispozitivele, nu doar în mesagerie (2.9.7)**

- **O schimbare, și este valabilă peste tot:** „Aceleași setări pe toate dispozitivele” are acum propria pagină în setările PC-ului și ale telefoanelor. Pe lângă mesagerie cuprinde despre ce ești anunțat, jurnalul, pingul, jurnalul modificărilor, actualizările, drumul spre PC și altele. PC-ul participă cu setările pe care le are în comun cu telefoanele.
- **Ce rămâne la fiecare dispozitiv:** designul, culorile, mărimile textului, autentificările, cheile și folderele nu se împart niciodată. La „Partajate din celelalte setări” fiecare dispozitiv poate lăsa deoparte și teme întregi.
- **Deja pornit?** Atunci fiecare dispozitiv mai întreabă o dată dacă se pot alătura și celelalte setări. Până spui da, se împarte doar mesageria. Toate dispozitivele au nevoie de această versiune.

## Aplicația pentru iPhone cu Liquid Glass (1.4.2)

- Din 1.4.2 aplicația pentru iPhone este nativă (SwiftUI). Pe **iOS 26** este desenată în *Liquid Glass* de la Apple; pe iOS 17–18 în sticlă mată. Instalează `…-iOS-unsigned.ipa` cu Sideloadly, ca până acum – PC-urile tale asociate rămân.
- **Setări → Aspect** alege stilul (automat, Liquid Glass, sticlă mată, carduri pline), sticlă clară sau obișnuită, culoarea de accent, fundalul (auroră, degrade, coperta jocului, simplu), întunecat/luminos și vibrația. **Avansat** deschide raza colțurilor, distanțele, transformarea, bara de file și bara de stare (iOS 26), copertele, inel sau bară, intervalul de actualizare, mărimea jurnalului, *întreabă înainte de oprire*. Valorile recomandate sunt marcate.
- Pictograma aplicației urmează ecranul principal: luminoasă, întunecată, nuanțată, iar pe iOS 26 sticlă clară sau nuanțată. iPhone-urile mai vechi de iOS 17 pot folosi varianta clasică Flutter (`…-iOS-Flutter-classic.ipa` din All-Files ZIP de la v2.4.9, ultima).

## Aplicația pentru iPhone cu fiecare detaliu și un design nou (2.0.5)

- **Fiecare card se deschide:** timpul de joc, realizările, Pachetele gratuite, biblioteca, orele totale, firul de alarmă și evenimentele Steam au acum fiecare o pagină proprie. La fel și fiecare joc, cu preț, timp de parcurgere, ProtonDB și realizările lui. Cele secrete rămân acoperite până le atingi. Aplicația Android are aceleași pagini.
- **Aspect nou pentru iOS 27:** coperțile se umplu cu culoare de jos în sus până la atingerea obiectivului, cifrele mari spun dintr-o privire ce se întâmplă, iar cardurile și butoanele sunt Liquid Glass. iPhone-urile mai vechi, de la iOS 17 încolo, primesc sticlă mată.
- **Și în afara aplicației:** activitate live pe ecranul de blocare și în Dynamic Island, widgeturi, comutatoare în Centrul de control, Siri și Scurtături și vibrații. Totul poate fi oprit sau reglat în setări.
- **Notă sinceră:** instalate cu Sideloadly, widgeturile vor arăta probabil doar un indiciu în loc de numere, pentru că fișierului nesemnat îi lipsește permisiunea Apple pentru un folder comun. Până acum, aceste extra-uri au rulat doar în simulatorul Apple, nu pe un iPhone adevărat.

## Aplicația pentru iPhone: nume, demo și AltStore (2.0.6)

- **Nume nou pe iPhone:** aplicația se numește acum *Idle Remote*. Nu este un produs oficial al Valve. Programul pentru PC și aplicația Android își păstrează numele, iar PC-urile tale asociate rămân.
- **Încearcă fără PC:** *Încearcă demo-ul* de pe ecranul de pornire sau de la *Despre* deschide fiecare pagină cu un PC inventat și jocuri inventate. Un banner o spune, nimic nu ajunge la Steam, iar o secundă valorează cât un minut.
- **TestFlight și AltStore PAL sunt pregătite, dar încă nu sunt deschise.** Au nevoie de un cont Apple plătit și de verificarea fiecărei versiuni de către Apple. Până atunci instalează cu Sideloadly ca înainte. AltStore PAL este disponibil doar în UE, Japonia și Brazilia.

## Notificări – direct din aplicația de telefon (2.3.7)

- **Android: pe loc, fără a doua aplicație:** Aplicația de telefon își ține propria legătură cu PC-ul, acasă direct și pe drum prin propria ta cutie poștală. Android arată pentru asta un mic mesaj silențios, pe care îl poți ascunde. Tu alegi ce este anunțat.
- **iPhone: pregătit, nu terminat:** Push-ul adevărat cere un cont Apple de dezvoltator plătit și o cheie în propria ta cutie poștală Cloudflare. Până atunci iOS hotărăște când are voie aplicația să se uite, deci un mesaj poate întârzia.
- **Buton de test:** Pe PC și în aplicația de telefon. Aplicația ntfy rămâne o altă cale, dar nu mai este necesară.
- **Dacă folosești cutia poștală:** Configureaz-o încă o dată pe PC, apoi mesajele ajung pe loc și pe drum. Telefoanele rămân asociate.

**Aplicația de telefon anunță versiunile noi (4.0.2)**

- **Telefonul te anunță când apare o versiune nouă:** notificarea numește versiunea și spune pe un rând ce este nou, în limba aplicației. O atingere deschide jurnalul modificărilor.
- **Fără un nou potop:** prima versiune este anunțată imediat, iar tot ce urmează în următoarele șase ore vine împreună, într-o singură notificare. Se poate și o dată pe zi, fiecare separat sau deloc.
- **Android și iPhone:** ambele aplicații pot face asta. Fără serviciul push de la Apple, iOS decide când poate verifica un iPhone, așa că acolo notificarea poate ajunge cu ore întârziere. Aplicația spune asta lângă comutator.
- **PC-ul tău găsește versiunea:** aplicația desktop o transmite imediat ce fișierele sunt gata, chiar dacă tocmai s-a actualizat singură. Pentru asta, căutarea actualizărilor trebuie să fie pornită acolo.

**Notificări: un mesaj în loc de 29 și setări mai ordonate (2.9.6)**

- **Un mesaj în loc de 29:** pachetele gratuite noi și jocurile terminate sunt strânse și sosesc împreună, de exemplu „Au sosit 29 pachete gratuite noi 💸”, cu primele nume dedesubt. Acum sunt numărate și pachetele pe care programul le adaugă singur imediat ce apar.
- **Întâi ce, apoi când:** pagina de notificări a aplicației de telefon întreabă acum în această ordine despre ce vrei să afli și când: imediat ce se liniștește, la un interval fix, o dată pe zi sau pe loc. „Când” este valabil pentru toate telefoanele acestui PC și se poate schimba pe telefon și pe PC.
- **Pentru prietenii spamului:** fiecare pachet ca mesaj separat există în continuare, ca „Imediat, fiecare separat (multe mesaje)”. Doar că nu mai este implicit.
- **ntfy s-a mutat în spate:** aplicația suplimentară este pliată și explicată mai bine. Pe Android nu are nimeni nevoie de ea, aplicația de telefon anunță singură. Ajută doar pe iPhone, dacă mesajele trebuie să sosească imediat.

## Push pe telefon (1.8.8)

Ajunge la telefon chiar și când aplicația de telefon este închisă sau ești plecat de acasă. Aplicația gratuită ntfy arată mesajele. Ele trec prin serverul ei, care le poate citi și vede adresa de internet a acestui PC.

1. Instalează pe telefon aplicația gratuită ntfy (App Store sau Google Play).
2. Atinge acolo + și introdu numele canalului de mai jos.
3. Trimite un test.

- **Cum funcționează:** Apple nu permite push pentru aplicațiile instalate cu Sideloadly, așa că mesajele le primește aplicația gratuită *ntfy* (iPhone și Android). Pornește-o, introdu o dată canalul privat în ntfy, trimite un test.
- **Alarmă când PC-ul amuțește:** dacă PC-ul îngheață sau pierde curentul ori internetul, telefonul sună după 30 de minute (reglabil). Alarma stă pregătită pe server, iar PC-ul o tot amână cât timp trăiește.
- **Și de pe telefon:** aplicațiile de telefon au o secțiune nouă care pornește push-ul, arată și copiază canalul și trimite un test.
- **Tu hotărăști:** implicit oprit, pentru că mesajele trec prin serverul ntfy. Ce se anunță, orele de liniște, gruparea, importanța, o limită zilnică, un server propriu și altele se pot seta, și în modul server fără fereastră.
- ntfy.sh permite un număr limitat de mesaje pe adresă de internet și zi. În spatele unui VPN le împarți cu străini. Cu un cont ntfy gratuit și tokenul lui ai porția ta.

## Raportul de dimineață (1.9.6)

Un mesaj scurt în fiecare dimineață: câte ore s-au adunat de la ultimul raport, jocuri gratuite noi, realizări și erori. Ce ajunge la telefonul tău printr-un server push străin conține doar cifre, dacă nu permiți acolo numele jocurilor.

- **În fiecare dimineață pe telefonul tău:** câte ore s-au adunat de la ultimul raport și la care jocuri, jocuri gratuite noi, realizări, erori și ce rulează chiar acum. Raportul ajunge în aplicația de telefon și, dacă mesajele push sunt pornite, și prin ntfy.
- **Nimic nu este numărat de două ori:** programul ține minte o imagine a bibliotecii tale și o compară în dimineața următoare. Opririle, pauzele și actualizările dintre timp nu schimbă nimic.
- **Puțin îți părăsește casa:** ce trece prin serverul ntfy conține doar numere. Numele jocurilor ajung acolo numai dacă pornești tu asta.
- **Tu hotărăști:** ora și zilele, ce conține, câte nume, cât de târziu mai poate veni dacă PC-ul a fost oprit, niciun mesaj când nu s-a întâmplat nimic. Un buton arată raportul oricând.

## Autentificare Steam cu telefonul (2.0.3)

Când Free Packages are nevoie de o autentificare nouă, o atingere în aplicația de telefon o pornește. PC-ul arată un cod QR, îl scanezi cu aplicația Steam oficială și aprobi acolo. Nicio parolă nu trece prin acest program. Are nevoie de telecomanda de telefon criptată.

- **Pornește de pe telefon, scanează la PC:** când conectarea Steam a expirat, aplicația de telefon arată ce PC întreabă. O atingere și acel PC arată un cod QR, îl scanezi și îl aprobi în aplicația oficială Steam, iar Pachetele gratuite continuă de unde s-au oprit.
- **Parola ta rămâne la Steam:** nu trece niciodată prin acest program. Legătura circulă doar prin conexiunea criptată spre telefonul tău, niciodată prin ntfy și niciodată în jurnal. Aprobă numai dacă tocmai ai atins tu însuți.
- **Se reînnoiește singură:** PC-ul păstrează conectarea aprobată criptat cu AES-256 și o reînnoiește fără browser. Poți opri asta și poți seta și mesajul spre telefon, timpul de așteptare și numele pe care îl arată Steam.
- **Notă sinceră:** cererea legăturii de la Steam a fost testată pe bune. Tot ce vine după aprobare a fost testat până acum doar cu un Steam simulat.

## Steam Deck (1.9.2)

Un plugin pentru [Decky Loader](https://decky.xyz/) arată starea idle-ului în Modul Joc. Deck-ul doar se uită și dă comenzi; idle-ul propriu-zis se întâmplă în continuare pe PC.

1. **Ia-ți Decky:** instalează Decky Loader în Modul Desktop, dacă nu îl ai încă.
2. **Descarcă pluginul:** tot în Modul Desktop, descarcă `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip` din lansare. Nu îl dezarhiva.
3. **Instalează:** înapoi în Modul Joc apasă butonul **…** → Decky (pictograma cu ștecher) → rotița. Pornește *Developer mode* la *General*, apoi alege *Developer → Install Plugin from ZIP File → Browse*.
4. **Asociază:** pornește pe PC telecomanda de pe telefon. În plugin alege *Caută în rețeaua de acasă* sau scrie adresa, compară amprenta cu cea de pe PC și scrie codul de 8 caractere.

- **Arată:** timpul de joc, realizările și Pachetele gratuite cu progres și timp rămas, jocurile care rulează acum și de ce este ceva în pauză. Un punct pe pictogramă o spune dintr-o privire: verde = rulează, galben = așteaptă, gri = oprit, roșu = PC-ul nu poate fi contactat.
- **Mesaje:** țintă atinsă, totul terminat, pachete adăugate, oprit; mai multe la *Setări*, alte opțiuni la *Avansat*.
- **Securitate:** aceeași criptare, aceeași verificare a certificatului și aceleași coduri de unică folosință ca în aplicația de telefon. Asocierea este păstrată pe Deck într-un fișier pe care îl poate citi doar utilizatorul Deck-ului; fișierul în sine nu este criptat. *Cod nou* sau o parolă nouă pe PC lasă pe dinafară un Deck pierdut.
- **Actualizări:** Decky nu actualizează singur pluginurile dintr-un fișier ZIP. Instalează noul ZIP în același fel; asocierea ta rămâne.
- **Notă sinceră:** până acum testat fără un Steam Deck adevărat. Focalizarea cu controllerul, tastatura de pe ecran și repausul sunt locurile cele mai probabile pentru surprize.

## Pe drum

### Telecomanda de telefon pe drum (fără VPN) (2.1.6)

Ajungi la acest PC de oriunde. Telefonul și PC-ul se întâlnesc la o cutie poștală din propriul tău cont Cloudflare gratuit. Cloudflare cară doar scrisori sigilate: sunt criptate și doar acest PC și telefoanele tale asociate au cheia.

1. Creează un cont gratuit la Cloudflare (sau folosește-l pe cel pe care îl ai).
2. Deschide pagina de tokenuri. Totul este deja completat: „Continue to summary”, apoi „Create Token”, și copiază-l.
3. Lipește-l aici și configurează. Programul folosește tokenul o singură dată și nu îl păstrează.
4. Apoi asociază-ți telefonul cu codul QR. O dată ajunge, pentru acasă și pentru drum.

- **Ajungi la PC de oriunde:** telefonul și PC-ul se întâlnesc la o mică cutie poștală din propriul tău cont Cloudflare gratuit. O configurezi o dată cu câteva clicuri la Setări, grupul Telecomanda de pe telefon. Aplicațiile de telefon învață singure drumul data viitoare când le deschizi acasă, fără un cod QR nou. Acasă vorbesc mai departe direct cu PC-ul.
- **Nimeni nu citește pe furiș:** fiecare mesaj este sigilat cu AES-256 înainte să plece de pe PC sau de pe telefon. Cloudflare cară doar plicuri închise. Nu se deschide niciun port în routerul tău, iar tu hotărăști dacă telefonul are voie, pe drum, să controleze, să se conecteze la Steam și să vadă jurnalul sau doar să privească.
- **Testat pe un iPhone adevărat:** calea prin Cloudflare merge prin date mobile, chiar și cu PC-ul și telefonul fiecare în propriul VPN (Proton VPN). Un VPN poate rămâne pornit, pe ambele dispozitive.
- **Un card în loc de două:** Wi-Fi acasă și Cloudflare pe drum stau acum împreună, cu explicații mai simple. După ce cutia poștală este configurată, pașii ei de configurare dispar.
- **Adresa rămâne:** adresa din codul QR este ținută minte. Alta este folosită numai după ce o confirmi. Telefoanele deja asociate nu sunt afectate.
- **Pe ce cale merge?** Cardul arată dacă telefonul tău este conectat chiar acum prin Wi-Fi, Tailscale sau Cloudflare sau când a fost ultima dată acolo. În toate cele trei ferestre de pe PC.
- De obicei lași asta așa cum este. Altă adresă este necesară doar pentru Tailscale sau o a doua rețea, iar programul întreabă înainte să schimbe. Cloudflare nu apare în această listă pentru că telefonul găsește singur acel drum. (2.2.3)

### Asociază un telefon de oriunde (2.7.2)

- **Nu e nevoie de rețeaua de acasă:** *Setări → Telecomanda de pe telefon → Acasă și pe drum* arată un cod QR. Scanează-l cu aplicația de telefon, prin date mobile, în alt Wi-Fi sau cu un VPN pornit. Până acum un telefon trebuia să fie măcar o dată în același Wi-Fi.
- **O invitație, nu o cheie universală:** codul QR lasă înăuntru un singur telefon, timp de 10 minute, și nu poate face nimic altceva. Ambele numere se pot seta. Codul comun de asociere nu este în el. Telefonul primește imediat o cheie proprie, deci îi poți da drepturi și îl poți deconecta ca pe oricare altul.
- **VPN-ului i se spune pe nume:** când PC-ul nu răspunde și un VPN este pornit, aplicația de telefon o spune acum și îți zice ce ajută, în loc de un simplu „nu poate fi contactat”.
- **De ce ai nevoie:** cutia poștală din propriul tău cont Cloudflare. PC-ul îți spune dacă a ta este prea veche și trebuie configurată încă o dată.

### Un telefon poate aduce alt telefon (2.8.8)

- **Nimeni nu trebuie să fie lângă PC:** un telefon de administrator arată un cod QR la *Administrează telefoanele → Asociază alt telefon*. Celălalt telefon îl scanează sau i-l trimiți ca link. Merge de oriunde, prin propria ta cutie poștală Cloudflare.
- **Tu hotărăști ce are voie cel nou:** doar să privească sau să controleze, cât timp este valabil codul QR și câte telefoane lasă să intre. Nu face niciodată un administrator; asta o faci tu după aceea, în listă. Dacă telefonul care invită își pierde drepturile de administrator, codul lui QR devine imediat nul.
- **De ce are nevoie:** de această versiune pe PC și pe telefonul de administrator și de cutia poștală. Telefonul nou are nevoie de versiunea 2.7.2 sau mai nouă.

### Lista telefoanelor: cât de veche este actualizarea de securitate Android? (2.9.4)

- **Vârsta reală a unui telefon Android:** telefoanele Pixel spun mereu doar „Android 17”, chiar și după actualizări mari. Lista telefoanelor asociate de pe PC arată acum și data actualizării de securitate. Aplicația de telefon o trimite doar PC-ului tău și din nou după fiecare actualizare.
- **Telefoanele rămase în urmă sar în ochi:** dacă actualizarea este mai veche de 90 de zile, apare lângă ea un ⚠. Poți stabili numărul de zile („Marchează actualizările de securitate mai vechi de atâtea zile”) sau poți opri data („Arată data actualizării de securitate la telefoanele Android”), ambele la *Telecomandă de pe telefon → Avansat*. Și aplicația de pe telefon are nevoie de această versiune.

### Cealaltă cale: Tailscale (VPN)

Instalează [Tailscale](https://tailscale.com/) pe PC și pe telefon și folosește adresa marcată *Tailscale* (100.x.x.x). Nu deschide niciun port în router.

**Proton VPN și compania nu ajută aici:** ele îți duc telefonul pe internet, nu la propriile tale dispozitive, iar Android rulează un singur VPN la un moment dat. Tailscale (gratuit pentru uz personal) îți leagă dispozitivele direct și criptat.

Dezvoltatori: API-ul este descris în [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## O mică petrecere când timpul tău de joc total atinge un obiectiv, pe PC și pe telefon (3.0.7)

- **20.000 de ore se împlinesc o singură dată:** când timpul tău total de joc atinge un obiectiv, PC-ul și aplicația de telefon spun asta. Fiecare obiectiv este sărbătorit exact o dată, și după o repornire. Dacă l-ai depășit cu cel mult 7 zile înainte de această actualizare, petrecerea se recuperează.
- **Nu stă în cale:** o notă mică cu butonul „Arată imaginea”, nimic mai mult. Așteaptă cât timp joci tu însuți, iar noaptea până dimineața.
- **O imagine de distribuit:** orele tale, zilele fără pauză, data și numărul de jocuri, lată, pătrată sau verticală. Pe PC o salvezi sau o copiezi, pe telefon o distribui. Rămâne pe dispozitivul tău până o faci. Toate obiectivele atinse se păstrează la *Obiective atinse*.
