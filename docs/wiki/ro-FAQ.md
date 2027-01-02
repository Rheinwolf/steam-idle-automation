# Întrebări frecvente și rezolvarea problemelor

## Întrebări

**Pot fi banat?**
Da, se poate întâmpla. Secțiunea 4 din [Acordul de abonare Steam](https://store.steampowered.com/subscriber_agreement/) interzice programele automate și dă ca exemplu timpul de joc falsificat. Valve poate deci să restricționeze sau să închidă un cont, chiar și fără avertisment. Și unele jocuri pot avea propriile reguli. Așa că folosește programul doar cu **propriul** tău cont și **niciodată cu jocuri care au protecție antitrișare**: acolo poate duce la blocare. Deblocarea realizărilor este oprită implicit.

**Trebuie ca jocul să fie instalat?**
Nu. Doar *un singur* joc instalat este util, pentru că `steam_api64.dll` este împrumutat de la el – și nici măcar asta nu mai este necesar din 0.7.3 (propriul `steamclient64.dll` al lui Steam).

**Pot juca normal între timp?**
Da. Din 0.7.2 idle-ul ia pauză cât timp joci tu însuți. Steam le poate arăta prietenilor jocul aflat în idle drept „joacă”. Din 1.5.2 și când joci pe alt dispozitiv, de ex. pe un Steam Deck.

**Pot folosi mai multe conturi Steam?**
Da, din 1.5.9: *Setări → Conturi Steam* comută între conturile pe care Steam le ține deja minte, fără parolă. Un singur cont este conectat la un moment dat, așa că doar unul stă în idle.

**De ce 30 de jocuri și nu mai multe?**
Steam permite 32 deodată pe cont. 30 îți lasă și ție loc.

**Trebuie ca PC-ul să rămână pornit?**
Da, timpul de joc se adună doar cât timp rulează programul. Oprește și continuă oricând – progresul este salvat.

**Programul Flutter pentru PC s-a încheiat**
Ultima lui versiune este v2.2.8 și rămâne disponibilă pe [o pagină proprie](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). O copie instalată funcționează în continuare, dar nu mai primește actualizări. Setările și progresul sunt comune: instalează programul din această lansare și mergi mai departe. Aplicațiile de telefon rămân și vin cu fiecare lansare.

**Unde s-a dus programul când l-am închis?**
Cu *Butonul X al ferestrei: Rulează în continuare lângă ceas* rămâne în idle și stă ca o pictogramă mică în zona de notificări, în dreapta jos pe bara de activități (poate în spatele săgeții ^). Dă clic pe ea pentru prezentarea generală, iar din meniu deschizi din nou fereastra sau alegi *Ieșire*. Se schimbă la *Setări → Extra*.

**Am găsit o eroare / o problemă de securitate.**
Erori: scrie-ne, vezi [Ajutor și contact](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/ro/SUPPORT.md). Probleme de securitate: raportează-le privat, vezi [politica de securitate](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/ro/SECURITY.md).

**Pot întreba Claude, ChatGPT sau alt AI despre progres?**
Da: *Setări → Asistenți AI (MCP)*, vezi [Asistenți AI](ro-AI-Assistants).

**Ce limbi vorbește programul?**
Programul Python vorbește 17: engleză, germană, franceză, spaniolă, italiană, portugheză (Brazilia), olandeză, polonă, rusă, ucraineană, turcă, japoneză, chineză (simplificată și tradițională), coreeană, arabă și hindi (1.4.0). Cu *Setări → Limbă: Auto / Sistem* urmează limba de afișare a Windowsului și folosește engleza dacă acea limbă lipsește. O schimbare se aplică după o repornire. **Te răzgândești oricând:** la „Setări → Limbi → Gestionează limbile” aduci alte limbi cu un clic sau le scoți pe cele de care nu ai nevoie, fără un Setup nou și fără administrator. O limbă aleasă, dar care lipsește, este adusă singură; asta se poate opri. (3.6.0) **35 de limbi în loc de 17:** programul vorbește acum și Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. La fel și aplicațiile pentru Android și iPhone și extensia de browser, iar fiecare limbă are propriul README. (3.6.3) **Pune-o acolo și există:** pune un fișier de limbă în `languages` sau un font în `fonts` și îl poți alege după următoarea pornire. Șterge-l și a dispărut. Nimic altceva nu trebuie schimbat. (3.6.5)

## Probleme

| Problemă | Soluție |
|---|---|
| Două activități live pe iPhone, una înghețată | Deschideți aplicația o dată, iar cea veche dispare. (3.9.9) |
| Cumpără cartonașele lipsă: preț necunoscut | PC-ul citește acum treptat prețurile tuturor seturilor potrivite, fie că telefonul este deschis sau nu. Întreabă Steam destul de încet, așa că o listă lungă durează câteva ore. După o repornire continuă de unde a rămas. (3.9.8) |
| Fereastra nu poate fi mutată după pornirea unui monitor | Revine singură după aproximativ trei secunde. Dacă nu: Esc, apoi Windows + săgeată stânga. (3.9.4) |
| Fereastra acoperă tot ecranul | **Ieși din ecranul complet** – înapoi la fereastră: acest buton, F11, Esc, un dublu clic pe bara de titlu sau tragi de bara de titlu. (3.7.7) |
| Testul nu arată nimic în Steam | Steam este pornit și conectat? Același utilizator Windows? Uită-te în fila 📜 Jurnal. |
| „Inițializarea Steam a eșuat” (cod de ieșire 3) | Steam nu rulează sau acest joc îl refuză (unele jocuri). Este sărit. |
| „Problemă cu DLL-ul” (cod de ieșire 2) | `steamclient64.dll` al lui Steam nu a fost găsit → verifică folderul Steam în Setări sau pune `steam_library` pe `game` și instalează un joc Steam mic oarecare. |
| Doar ~600 de jocuri în loc de toate | Actualizează la 0.5.4+ (noile fragmente appinfo ale lui Steam). Adaugă o cheie API pentru precizie deplină. |
| Timpii de joc par prea mari | Doar afișarea – reparat în 0.7.9. Numărul lui Steam este cel corect. |
| Pachete gratuite: „rate limited” | Limita Steam (≈30 la 90 min). Programul așteaptă singur. |
| Pachete gratuite: HTTP 403 | Pachet blocat pentru contul/regiunea ta; este sărit. Dacă eșuează *toate*: conectează-te din nou. |
| Fereastra de conectare se închide imediat | Actualizare Edge/Chrome; încearcă din nou sau folosește alt browser. |
| Fereastra îngheață la *Caută actualizări* (Python, 1.2.5–1.4.3) | Reparat în 1.4.4. Instalează 1.4.4 o dată cu Setup-ul pentru Windows de pe pagina lansării (nu prin fereastra de actualizare). |
| Verificarea profilului Steam o ia mereu de la capăt cu biblioteca mea | Reparat în 1.4.6: răspunsurile rămân proaspete cel puțin 7 zile. *Teme și setări → Cache și catalogul Steam* ③ arată ambele etape. |
| Număr de realizări prea mare în timpul unei rulări (Python, până la 2.1.7) | Reparat în 2.1.8. Numărul greșit era doar afișat, nu s-a deblocat nimic în plus. |
| Cache-ul „App details” are doar câteva zeci de intrări | Normal: se umple doar la nevoie, când revendici pachete gratuite, pentru aplicațiile despre care catalogul Steam nu poate răspunde. |
| Telefonul nu se poate conecta | Același Wi-Fi? Firewallul permite? Telecomanda este pornită? Adresa corectă (nu 127.0.0.1)? Pe drum: *Pe drum: prin Cloudflare (fără VPN)* / Tailscale. |
| Browserul avertizează despre certificat | Normal (certificat făcut de PC). Continuă o dată. |
| Defender / SmartScreen / antivirusul avertizează („Trojan”, „Wacatac”) | O alarmă falsă: programul nu este semnat digital și este împachetat cu PyInstaller. Descarcă doar de pe pagina oficială Releases și compară SHA-256 afișat acolo. Apoi alege *Permite* în Securitate Windows și raportează-l la [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: „aplicația este deteriorată” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Jurnale

Fila 📜 Jurnal → *Deschide fișierul jurnal*. Pune nivelul pe *Tot* (`debug_log_level: all`) ca să vezi fiecare pas. Secretele sunt ascunse automat, așa că poți trimite și fragmente din jurnal, vezi [Ajutor și contact](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/ro/SUPPORT.md).
