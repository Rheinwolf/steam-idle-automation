# Date și confidențialitate

## Unde sunt datele mele?

Implicit în **`Documents/Steam Idle Automation`** – comun pentru toate versiunile. *Setări → Folder de date* poate trece la: lângă program (portabil), folderul de date de aplicații al sistemului sau orice folder alegi tu. Fișierele existente sunt copiate, nimic nu este șters.

## Fișiere

| Fișier | Conținut |
|---|---|
| `config.json` | toate setările |
| `done.json` / `achievements_done.json` | jocurile terminate (ca să poți opri și continua) |
| `claimed_free.json` | pachetele gratuite revendicate și sărite, contorul de activări |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | cache-uri cu date din magazinul Steam; `free_cache.json` și `appdetails_cache.json` sunt salvate lizibil, câte o intrare pe rând (0.9.5) |
| `steam_catalog.json` (1.1.9) | toate cache-urile, în propriul lor folder (implicit `<data folder>\cache`, de schimbat în setări); nou în 1.1.9: `steam_catalog.json` = fiecare aplicație de pe Steam cu numărul ei de realizări |
| `steam_cache.db` (1.3.1) | fiecare cache într-un singur fișier SQLite din folderul cache (catalog, verificarea profilului, căutarea Pachetelor gratuite, detalii din magazin, prețuri, etichete, feluri de licențe); cache-urile JSON de mai sus sunt preluate o dată și apoi șterse. *Setări → Administrarea cache-ului*: actualizează, șterge, exportă ca JSON, doar în memorie |
| `store_pictures.db` (2.1.4) | Imagini de jocuri (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Lista jocurilor, Steam Family, Listă de dorințe, Inventar, Prețuri de piață, Stocul botului de schimb, Cele mai noi versiuni de moduri |
| `ping_history` / `steam_cache.db` (2.3.3) | Istoricul ping-urilor. Cât au avut nevoie telefonul și PC-ul ca să își răspundă. Îl arată aplicația de telefon. Există doar aici, așa că „Actualizează” nu schimbă nimic, iar ștergerea este definitivă. |
| `net_history` / `steam_cache.db` (2.8.5) | Căderi de internet: început, sfârșit, durată și ce a ieșit din comparația cu Steam. Există doar aici, așa că ștergerea este definitivă. |
| `store_pictures.db` (1.7.4) | Imagini ale întregului magazin Steam, doar dacă le-ai pornit |
| `family.json` (1.6.9) | Familia Steam: membri, jocuri comune, jucate ultima dată |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Jurnalul modificărilor, încărcat de pe GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Catalog de pachete: fiecare pachet Steam: nume, preț, conținut, și cele din afara magazinului. Actualizarea întreabă de prețuri și schimbări și nu șterge nimic. |
| `price_history` / `steam_cache.db` (2.3.8) | Istorice de preț: cât costau obiectele și cât valora inventarul tău. Actualizarea le marchează ca vechi, la următoarea privire este întrebat din nou Steam; nu se pierde nimic. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Istoricul inventarului: câte bucăți ai avut din fiecare obiect și când, cu prețuri. Există doar aici, așa că „Actualizează” nu schimbă nimic, iar ștergerea este definitivă. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Piața Steam: fiecare obiect de pe piața Steam cu preț și oferte. Actualizarea parcurge din nou piața și nu șterge nimic. |
| `market_history.db` (2.4.4) | Istoricele de preț ale pieței: cât costa fiecare obiect de pe piața Steam, într-un fișier propriu (market_history.db). Actualizarea continuă să încarce ce lipsește. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Lista ta de prieteni și cartonașele celor cu care ai comparat. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Lista ta de prieteni și orele prietenilor tăi în jocurile lor, așa cum le arată Steam tuturor. Numele și orele prietenilor merg atunci de la acest PC la telefon, mereu pe linia criptată. Telefonul nu salvează nimic din ele. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Câte realizări au prietenii tăi în jocurile lor, așa cum le arată Steam tuturor. Numele prietenilor și realizările lor merg atunci de la acest PC la telefon, mereu pe linia criptată. Steam le arată oricum pe ambele tuturor, iar telefonul nu salvează nimic din ele. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Grupurile tale salvate pentru seara de joc: un nume și SteamID-urile prietenilor din el, plus cine a fost bifat ultima dată. Ce spune magazinul despre un joc este păstrat câteva ore. Rămâne pe acest PC. Numele prietenilor tăi și ce jocuri au merg atunci de la acest PC la telefon, mereu pe linia criptată. Steam le arată oricum pe ambele tuturor, iar telefonul nu salvează nimic din ele. |
| `purchases.json` (3.3.0) | Cumpărăturile tale Steam: ziua, numele, prețul și numărul tranzacției și ce joc ai ales pentru un nume. Fără date de plată. Rămâne pe acest PC. |
| `card_watch.json` (3.3.1) | Pentru fiecare cont Steam: când s-a uitat ultima dată Paznicul cartonașelor, ce jocuri mai aveau cartonașe și pe care le-ai oprit manual. Rămâne pe acest PC. |
| `wish_prices.json` (3.3.3) | Pentru fiecare cont Steam: prețurile tale dorite, cele mai mici prețuri ale jocurilor din lista ta de dorințe și despre ce oferte ai fost anunțat. Rămâne pe acest PC. |
| `steam_level.json` (3.3.5) | Pentru fiecare cont Steam: nivelul tău, XP-ul tău zi după zi și câte insigne ai. Rămâne pe acest PC. |
| `steam_check.json` (3.3.7) | Ce s-a ales de fiecare întrebare către Steam, cât a durat răspunsul, când a fost ultima dată în regulă și pentru ce cont Steam. Niciodată ce spun răspunsurile. Rămâne pe acest PC. |
| `shot_guard.json` (3.3.8) | Ce capturi de ecran au fost copiate, sub ce nume, și folderul fiecărui joc. Fără imagini. Rămâne pe acest PC. |
| `room_guard.json` (3.4.0) | Ce unități au fost raportate ca aproape pline și când. Rămâne pe acest PC. |
| `play_diary.json` (3.4.1) | Ce jocuri ai jucat tu însuți, de când până când. Rămâne pe acest PC; telefoanele asociate se pot uita, dacă nu oprești asta. |
| `trophies.json` (3.4.3) | Realizările tale deblocate, cu numele lor și cât de rare sunt, câte o listă pe cont Steam. Rămâne pe acest PC; telefoanele asociate se pot uita, dacă nu oprești asta. |
| `shame_pile.json` (3.4.4) | Stările puse de tine manual și cât de înalt a fost mormanul în fiecare zi, pe cont Steam. Rămâne pe acest PC; telefoanele asociate se pot uita, dacă nu oprești asta. |
| `gone_games.json` (3.4.7) | Ce a spus ultima dată magazinul Steam despre fiecare dintre jocurile tale, de când a dispărut un joc și ultimele schimbări, pe cont Steam. Rămâne pe acest PC; telefoanele asociate se pot uita la listă, dacă nu oprești asta. |
| `addons.json` (3.4.9) | DLC-urile jocurilor tale, ultimele lor prețuri cunoscute, pe care le ai și care sunt noi, pe cont Steam. Rămâne pe acest PC; telefoanele asociate se pot uita la liste, dacă nu oprești asta. |
| `launch_options.json` (3.5.0) | Opțiunile de lansare Steam, așa cum le-a citit programul ultima dată, ce așteaptă să fie scris și schimbările din ultimul an, pe cont Steam. Folderul `launch_backups` de lângă el ține copii ale fișierului Steam de dinaintea fiecărei scrieri. Ambele pot conține parole, dacă ai pus vreuna într-o opțiune de lansare. Rămân pe acest PC. |
| `players_now.json` (3.5.2) | Câți oameni jucau fiecare dintre jocurile tale: ultimul număr, cel mai bun număr al fiecărei zile, cel mai mare văzut și mesajele despre ele. Steam este întrebat doar despre numărul unui joc, niciodată cu contul tău. |
| `cloud_saves.json` (3.5.3) | Care dintre jocurile tale au fișiere în Steam Cloud, câte și cât de mari, și pe care le-ai copiat când. Copiile în sine sunt în folderul ales de tine. Programul întreabă pagina proprie a lui Steam cu conectarea ta web și nimeni altcineva nu află. |
| `jotter.json` (3.5.5) | Ce ai scris despre fiecare joc, nota ta, dacă este fixat și când l-ai schimbat ultima dată. La notițele șterse rămâne doar ora, ca o copie mai veche să nu le aducă înapoi. Nimic din asta nu pleacă la Steam sau altundeva. |
| `other_shops.json` (3.5.6) | Jocurile din celelalte magazine, așa cum au fost citite ultima dată: nume, magazin, dacă este instalat, orele tale de acolo și despre ce potriviri ai fost deja anunțat. Fără foldere și fără conectări. Nimic din asta nu pleacă la Steam, la magazine sau altundeva. |
| `companions.json` (3.5.8) | Programele adăugate de tine: nume, fișier, opțiuni de pornire, folder, jocuri și ce se întâmplă la final, plus istoricul pornirilor și al încheierilor. Rămâne pe acest PC; telefoanele primesc doar nume și stări. |
| `mod_watch.json` (3.5.9) | Modurile tale din Atelier: număr, nume, joc, mărime, ultima schimbare, de când a dispărut unul și care au o copie. Rămâne pe acest PC; Steam este întrebat doar cu numerele modurilor. Copiile stau în folderul ales de tine. |
| `languages/` (3.6.0) | Limbile pe care le-ai adus mai târziu. Programul le încarcă de pe GitHub. Poți pune acolo fișiere de limbă făcute de tine, iar actualizările le lasă în pace (3.6.5). |
| `downloads.json` (3.4.6) | Ce jocuri a descărcat Steam, cu mărime, durată și viteză, timp de un an, dacă nu alegi altfel. Rămâne pe acest PC; telefoanele asociate se pot uita, dacă nu oprești asta. |
| `friend_status.json` (3.2.9) | Starea ta Steam de dinaintea rulării, pentru fiecare cont Steam, ca să revină și după o prăbușire. Rămâne pe acest PC. |
| `card_buy` / `steam_cache.db` (3.2.7) | Insignele tale, cartonașele din ele și cât costă pe piață cele lipsă. |
| `game_news` / `steam_cache.db` (3.2.4) | titlurile și primele cuvinte ale celor mai noi postări despre jocurile tale. Golit, se umple din nou singur; marcajele de citit și stelele rămân. |
| `market_watch.json` (2.6.1) | Listă de urmărire / Alarmă de preț |
| `own_games.json` (1.7.2) | propriile tale jocuri din ultimele minute, ca programul următor să nu le ia drept alt dispozitiv |
| `eta_stats.json` | ce a învățat estimarea timpului |
| `window_python.json` | unde era fereastra ultima dată (monitor, poziție, mărime, maximizată/ecran complet) |
| `first_seen.json` | când a apărut prima dată un joc (protecția rambursării) |
| `own_prices.json` | prețurile tale proprii (ținta de preț pe oră) |
| `own_times.json` (1.6.4) | timpii tăi proprii de parcurgere |
| `rank_hunter.json` (1.9.5) | timpul total de joc măsurat și ultimul răspuns de la Steam Ladder; locul tău la fiecare privire (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | memoria Paznicului și a alarmei de oferte |
| `release_calendar.json` (2.8.1) | datele din calendarul lansărilor, ce a fost deja anunțat, jocurile trecute pe mut |
| `news_marks.json` (3.2.4) | Știri despre jocurile tale: ce postări ai citit, jocurile cu stea și jocurile ascunse |
| `perfect_games.json` (3.2.0) | jocurile la 100 % cu numărul lor de realizări și care dintre ele și-au pierdut procentul |
| `free_live.json` (1.8.4) | descoperiri live și pachete gratuite care încă nu au apărut (lista de schimbări a lui Steam) |
| `phone_push.json` (1.8.8) | mesajele push care încă așteaptă, numărul de azi și ora alarmei pentru „offline” |
| `morning_report.json` (1.9.6) | Imaginea bibliotecii tale pentru raportul de bună dimineața și ultimul raport |
| `messenger.json`, `messenger_post.json` (2.5.8) | Mesagerie: cheile și chaturile acestui PC, criptate, și scrisorile sigilate care încă își așteaptă cititorul |
| `rgb_restore.json` (2.0.9) | Vechea iluminare a PC-ului, ca să poată reveni; există doar cât timp programul o controlează |
| `steam_login_profile/phone_login.json` (2.0.3) | Conectare Steam cu telefonul: păstrează această conectare criptată și o reînnoiește singură |
| `keys_redeemed.json` | cheile activate, **mascate** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificatul telecomenzii de pe telefon |
| `steam_idle.log` (+ părți) | fișierul jurnal |
| `self_destruct_….log` (2.6.6) | Modul autodistrugere: jurnale de prăbușire, câte unul pe rulare |
| `self_destruct_backup/` (2.6.6) | Modul autodistrugere: copii ale setărilor, listelor și bazelor de date de dinaintea ultimelor trei porniri |
| `accounts/` (1.5.9) | listele și setările conturilor care nu sunt folosite, câte un folder pe cont, cu secretele criptate; `steam_backup/` ține copiile setărilor Steam. Pachetul de transfer conține doar datele de conectare ale contului folosit |
| `version_backups/`, `version_back_*.json` (2.2.0) | Downgrade: copie a setărilor și listelor înaintea unui downgrade |
| `screenshots/` (1.6.3) | copii ale capturilor de ecran șterse (`shots_backup_dir` schimbă folderul). Numele elementelor din Atelier sunt cerute de la Steam fără contul tău și păstrate în cache |
| `control_….json` (1.5.5) | cum găsește linia de comandă programul care rulează (portul și o cheie de unică folosință, pe care doar tu o poți citi, ștearsă când se încheie programul) |
| `savegames/`, `collections_backup/` | copii de siguranță, și cele automate (3.3.4) |
| `location.json` (pe utilizator) | ce folder de date este activ |

## Fișiere lizibile și sortate (1.1.7)

Toate fișierele JSON sunt salvate lizibil, câte o intrare pe rând, cu intrările sortate de la A la Z și de la 0 la infinit (AppID-urile după valoare: 9, 10, 100). O intrare nouă, de exemplu un joc abia verificat, este pusă la locul ei, nu la sfârșit. Listele la care contează ordinea (reguli de colecții, rezultate de căutare, cronologii) își păstrează ordinea. Fișierul jurnal nu este schimbat.

## Salvare sigură și recuperare (1.0.2)

- Fiecare fișier este scris întâi într-un fișier temporar cu nume unic, verificat și abia apoi pus în locul celui vechi. O prăbușire, o pană de curent sau un disc plin lasă neatinsă versiunea de dinainte.
- Înainte de fiecare salvare, ultima versiune bună este păstrată ca `<file>.bak` (o copie pe fișier). Dacă un fișier este stricat la pornire, programul îl restaurează singur din `.bak`, îl păstrează pe cel stricat ca `<file>.corrupt` și îți spune asta.
- Dacă o salvare eșuează (disc plin, fără drept de scriere), vezi un mesaj clar – nu este arătată niciodată ca salvată.

## Ce pleacă și unde

- Programul vorbește **doar** cu Steam (magazin, comunitate, Web API) și – dacă le folosești – cu IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder și GitHub (verificarea actualizărilor).
- Dacă alegi push pentru actualizări (1.8.5), și cu ntfy.sh: acesta îți vede adresa IP și versiunea programului. Altceva nu primește de la program.
- Fără telemetrie, fără cont la noi, fără cloud.
- Telecomanda de pe telefon: telefon ↔ PC direct, criptat.
- Telecomanda de pe telefon pe drum (2.1.6, doar dacă o configurezi): mesaje sigilate trec prin propriul tău cont Cloudflare. Cloudflare vede adrese de internet, ora și mărimea, dar nu și conținutul.
- Internet și adrese IP (2.8.5): întreabă Cloudflare de la ce adresă vine acest PC, și doar cât timp cineva se uită la prezentarea generală pe PC sau pe telefon. Altceva nu este trimis.
- Notificări – direct din aplicația de telefon (2.3.7): notificările sunt opționale. Aplicația întreabă singură PC-ul tău dacă e ceva nou. Doar dacă pui o cheie push Apple în propria ta cutie poștală Cloudflare, acea cutie poștală păstrează adresa push a acestui iPhone, iar Apple livrează un mesaj scurt și general; numele jocurilor nu apar în el. Aplicația separată ntfy este o altă cale, cu propriile ei reguli.
- Mesagerie (2.5.8): fiecare mesaj este sigilat pe dispozitivul care îl trimite și se deschide doar pe cele care îl primesc (HPKE cu X25519 și AES-256, semnat cu Ed25519). Nu îl poate citi nici Cloudflare, nici, între două telefoane, PC-ul de la mijloc. PC-ul vede cine cui scrie și când, și cam cât de mult. Cloudflare vede doar că trece ceva pe acolo.
- Setările programului pe telefon (2.9.8): **Încă doar pe PC:** tabelele, conectările, butoanele, aspectul și câteva lucruri care te-ar putea lăsa pe dinafară. Parolele și cheile nu călătoresc niciodată, telefonul vede doar dacă este una salvată. Urmează mai multe, pas cu pas.
- Mesagerie (2.9.5): cu aceleași setări pe toate dispozitivele, cele care participă își spun unele altora setările, sigilate ca orice mesaj. Nimeni nu participă fără un da dat chiar pe dispozitiv. Cine participă poate schimba setări și pentru ceilalți, de exemplu când sunt șterse mesajele vechi.
- Noutăți pe Discord, Telegram, Home Assistant sau la adresa ta proprie (2.6.0, doar dacă le configurezi): mesajul ajunge acolo direct de pe PC-ul tău. Discord și Telegram îl pot citi și îți văd adresa IP. Numele jocurilor pot fi lăsate deoparte.
- Jocuri gratuite la Epic, GOG și Prime Gaming (2.6.4, se poate opri): aplicația citește pagini publice ale Epic, GOG și Amazon, fără conectare și fără cookie-uri. Magazinele îți văd adresa IP; Epic și GOG primesc și cele două litere ale țării tale.
- Steam Replay (2.6.8, se poate opri): când deschizi retrospectiva anului, aplicația cere de la Steam Replay-ul tău, cu conectarea ta Steam sau cu cheia ta Web API. Cererea merge doar la Steam și nimic din răspuns nu este salvat.
- Încărcarea unui font (3.6.1): doar când apeși „Încarcă”, programul ia fișierul de la Google (fonts.gstatic.com, și fonts.google.com dacă s-a mutat). Google îți vede atunci adresa IP și ce font este. Fără acel clic nu este întrebat nimeni.

## Secrete

- **Parola Steam:** nu este niciodată nevoie de ea, nu este salvată niciodată.
- **Toate celelalte secrete** (cheia API, asocierea telefonului, cheia AI, cheia IsThereAnyDeal/SteamGridDB, conectarea Steam ținută minte): în `config.json`, criptate cu AES-256-GCM (`sia1:…`). Cheia principală stă în seiful sistemului (Windows DPAPI, macOS Keychain, Linux Secret Service) sau, dacă nu există unul, într-un fișier cheie pe care doar tu îl poți citi (`master_key.json`). Jurnalul ascunde singur cheile, cookie-urile și codurile.
- **PC sau cont nou (1.3.6):** *Setări → Criptare și transfer → Creează pachet de transfer*, alege o parolă, copiază folderul de date și pachetul, apoi *Importă pachet de transfer* pe PC-ul nou.
- Nu da nimănui `config.json` sau capturi de ecran cu setările.

## Șterge totul

Dezinstalează programul, apoi șterge `Documents/Steam Idle Automation` și folderul cheii principale: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (plus intrarea `SteamIdleAutomation` din Keychain), Linux `~/.config/SteamIdleAutomation`.

## O privire în steam_cache.db (1.3.1)

`steam_cache.db` este un fișier SQLite obișnuit, așa că îl poate deschide orice vizualizator SQLite. Gratuitul [DB Browser for SQLite](https://sqlitebrowser.org) merge bine:

1. Instalează DB Browser for SQLite și alege *File → Open Database Read Only…*, apoi `steam_cache.db` din folderul tău cache (*Setări → Folder cache → Deschide*). Doar pentru citire este sigur și cât timp rulează aplicația.
2. Fila *Browse Data*, tabelul `docs`: `doc` este cache-ul (de exemplu `steam_catalog`), `key` intrarea (adesea un AppID), `value` intrarea ca JSON. Scrie în rândul de filtrare de deasupra unei coloane ca să cauți, de exemplu `steam_catalog` sub `doc` și `620` sub `key`.
3. Tabelul `doc_info` arată când s-a schimbat ultima dată fiecare cache, tabelul `meta` versiunea formatului și ora ultimei actualizări a fiecărui cache.
4. Fila *Execute SQL* răspunde la întrebări, de exemplu `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Preferi un singur fișier simplu? *Setări → Administrarea cache-ului → Exportă ca JSON* scrie cache-ul ales în `<cache folder>\export\<cache>.json`. Nu edita baza de date cât timp rulează aplicația.
