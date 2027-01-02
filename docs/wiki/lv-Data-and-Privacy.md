# Dati un privātums

## Kur ir mani dati?

Pēc noklusējuma mapē **`Documents/Steam Idle Automation`** – kopīgi visām versijām. *Iestatījumi → Datu mape* var pārslēgt uz: blakus programmai (pārnēsājama), sistēmas programmu datu mapi vai jebkuru jūsu izvēlētu mapi. Esošie faili tiek nokopēti, nekas netiek dzēsts.

## Faili

| Fails | Saturs |
|---|---|
| `config.json` | visi iestatījumi |
| `done.json` / `achievements_done.json` | pabeigtās spēles (lai varat apturēt un turpināt) |
| `claimed_free.json` | aktivizētās un izlaistās bezmaksas pakotnes, aktivizēšanas skaitītājs |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | Steam veikala datu kešatmiņas; `free_cache.json` un `appdetails_cache.json` tiek saglabāti lasāmi, pa vienam ierakstam rindā (0.9.5) |
| `steam_catalog.json` (1.1.9) | visas kešatmiņas savā mapē (noklusējums `<data folder>\cache`, maināms iestatījumos); jauns versijā 1.1.9: `steam_catalog.json` = visas Steam programmas ar sasniegumu skaitu |
| `steam_cache.db` (1.3.1) | visas kešatmiņas vienā SQLite failā kešatmiņas mapē (katalogs, profila pārbaude, bezmaksas pakotņu meklēšana, veikala dati, cenas, birkas, licenču veidi); iepriekšējās JSON kešatmiņas vienreiz tiek pārņemtas un tad dzēstas. *Iestatījumi → Kešatmiņas pārvaldība*: atsvaidzināt, dzēst, eksportēt kā JSON, tikai atmiņā |
| `store_pictures.db` (2.1.4) | Spēļu attēli (Steam, SteamGridDB) |
| `library_cache`, `family`, `wishlist_cache`, `inventory_cache`, `market_prices`, `trade_stock`, `mod_releases` / `steam_cache.db` (2.1.4) | Spēļu saraksts, Steam ģimene, vēlmju saraksts, inventārs, tirgus cenas, maiņas bota krājumi, jaunākās modifikāciju versijas |
| `ping_history` / `steam_cache.db` (2.3.3) | Ping vēsture. Cik ilgi tālrunis un dators viens otram atbildēja. To rāda tālruņa lietotne. Tā ir tikai šeit, tāpēc “Atsvaidzināt” neko nemaina, bet dzēšana ir galīga. |
| `net_history` / `steam_cache.db` (2.8.5) | Interneta pārtraukumi: sākums, beigas, ilgums un ko atklāja salīdzinājums ar Steam. Tas ir tikai šeit, tāpēc dzēšana ir galīga. |
| `store_pictures.db` (1.7.4) | Visa Steam veikala attēli, tikai ja tos ieslēdzāt |
| `family.json` (1.6.9) | Steam ģimene: dalībnieki, koplietotās spēles, pēdējoreiz spēlēts |
| `changelog_cache` / `steam_cache.db` (2.1.3) | Izmaiņu žurnāls, ielādēts no GitHub |
| `steam_packages` / `steam_cache.db` (2.1.9) | Pakotņu katalogs: visas Steam pakotnes: nosaukums, cena, saturs, arī tās, kas nav veikalā. Atsvaidzināšana jautā par cenām un izmaiņām un neko nedzēš. |
| `price_history` / `steam_cache.db` (2.3.8) | Cenu vēstures: cik priekšmeti maksāja agrāk un cik vērts bija jūsu inventārs. Atsvaidzināšana tās atzīmē kā vecas, nākamais skatiens jautā Steam no jauna; nekas nezūd. |
| `inventory_log` / `steam_cache.db` (2.4.0) | Inventāra vēsture: cik katra priekšmeta jums bija un kad, ar cenām. Tā ir tikai šeit, tāpēc “Atsvaidzināt” neko nemaina, bet dzēšana ir galīga. |
| `market_catalog` / `steam_cache.db` (2.3.8) | Steam tirgus: katrs Steam tirgus priekšmets ar cenu un piedāvājumiem. Atsvaidzināšana vēlreiz iziet cauri tirgum un neko nedzēš. |
| `market_history.db` (2.4.4) | Tirgus cenu vēstures: cik agrāk maksāja katrs Steam tirgus priekšmets, savā failā (market_history.db). Atsvaidzināšana turpina ielādēt to, kas trūkst. |
| `card_swaps` / `steam_cache.db` (2.6.5) | Jūsu draugu saraksts un to cilvēku kolekcijas kārtis, ar kuriem salīdzinājāt. |
| `friend_hours` / `steam_cache.db` (3.1.2) | Jūsu draugu saraksts un draugu stundas viņu spēlēs, kā Steam tās rāda visiem. Jūsu draugu vārdi un stundas tad no šī datora dodas uz tālruni, vienmēr pa šifrēto līniju. Tālrunis neko no tā neglabā. (3.2.1) |
| `friend_achievements` / `steam_cache.db` (3.2.6) | Cik sasniegumu jūsu draugiem ir viņu spēlēs, kā Steam tos rāda visiem. Jūsu draugu vārdi un viņu sasniegumi tad no šī datora dodas uz tālruni, vienmēr pa šifrēto līniju. Steam abus tik un tā rāda visiem, un tālrunis neko no tā neglabā. |
| `ng_groups`, `ng_people` / `config.json` (3.6.7) | Jūsu saglabātās spēļu vakara grupas: nosaukums un tajā esošo draugu SteamID, un kas pēdējoreiz bija atzīmēts. Veikala dati par spēli tiek glabāti dažas stundas. Tas paliek šajā datorā. Jūsu draugu vārdi un viņu spēles tad no šī datora dodas uz tālruni, vienmēr pa šifrēto līniju. Steam abus tik un tā rāda visiem, un tālrunis neko no tā neglabā. |
| `purchases.json` (3.3.0) | Jūsu Steam pirkumi: diena, nosaukums, cena un darījuma numurs, un kuru spēli nosaukumam izvēlējāties. Nekādu maksājumu datu. Tas paliek šajā datorā. |
| `card_watch.json` (3.3.1) | Katram Steam kontam: kad kāršu sargs pēdējoreiz skatījās, kurām spēlēm vēl bija kārtis un kuras apturējāt ar roku. Tas paliek šajā datorā. |
| `wish_prices.json` (3.3.3) | Katram Steam kontam: jūsu vēlmes cenas, vēlmju saraksta spēļu zemākās cenas un par kuriem piedāvājumiem jums jau paziņots. Tas paliek šajā datorā. |
| `steam_level.json` (3.3.5) | Katram Steam kontam: jūsu līmenis, jūsu XP pa dienām un cik nozīmīšu jums ir. Tas paliek šajā datorā. |
| `steam_check.json` (3.3.7) | Kas notika ar katru jautājumu Steam, cik ilgi bija jāgaida atbilde, kad tas pēdējoreiz izdevās un kuram Steam kontam. Nekad – ko atbildes saka. Tas paliek šajā datorā. |
| `shot_guard.json` (3.3.8) | Kuri ekrānuzņēmumi tika nokopēti, ar kādiem nosaukumiem, un katras spēles mape. Attēlu nav. Tas paliek šajā datorā. |
| `room_guard.json` (3.4.0) | Par kuriem diskiem ziņots, ka tie ir gandrīz pilni, un kad. Tas paliek šajā datorā. |
| `play_diary.json` (3.4.1) | Kuras spēles spēlējāt paši, no cikiem līdz cikiem. Tas paliek šajā datorā; savienotie tālruņi to var apskatīt, ja vien to neizslēdzat. |
| `trophies.json` (3.4.3) | Jūsu atbloķētie sasniegumi ar nosaukumiem un to, cik reti tie ir, viens saraksts katram Steam kontam. Tas paliek šajā datorā; savienotie tālruņi to var apskatīt, ja vien to neizslēdzat. |
| `shame_pile.json` (3.4.4) | Ar roku iestatītie stāvokļi un cik augsta kaudze bija katru dienu, katram Steam kontam. Tas paliek šajā datorā; savienotie tālruņi to var apskatīt, ja vien to neizslēdzat. |
| `gone_games.json` (3.4.7) | Ko Steam veikals pēdējoreiz teica par katru jūsu spēli, kopš kura laika spēles vairs nav, un jaunākās izmaiņas, katram Steam kontam. Tas paliek šajā datorā; savienotie tālruņi sarakstu var apskatīt, ja vien to neizslēdzat. |
| `addons.json` (3.4.9) | Jūsu spēļu DLC, to pēdējās zināmās cenas, kuri no tiem jums pieder un kuri ir jauni, katram Steam kontam. Tas paliek šajā datorā; savienotie tālruņi sarakstus var apskatīt, ja vien to neizslēdzat. |
| `launch_options.json` (3.5.0) | Steam palaišanas opcijas, kā programma tās pēdējoreiz nolasīja, kas gaida ierakstīšanu, un pēdējā gada izmaiņas, katram Steam kontam. Blakus esošajā mapē `launch_backups` ir Steam faila kopijas no laika pirms katras ierakstīšanas. Abos var būt paroles, ja kādu ierakstījāt palaišanas opcijā. Tie paliek šajā datorā. |
| `players_now.json` (3.5.2) | Cik cilvēku spēlēja katru jūsu spēli: pēdējais skaitlis, katras dienas labākais skaitlis, augstākais redzētais un ziņojumi par tiem. Steam tiek vaicāts tikai pēc spēles numura, nekad ar jūsu kontu. |
| `cloud_saves.json` (3.5.3) | Kurām jūsu spēlēm ir faili Steam mākonī, cik daudz un cik lieli, un kuri no tiem kad tika nokopēti. Pašas kopijas ir jūsu izvēlētajā mapē. Programma jautā Steam paša lapai ar jūsu tīmekļa pierakstīšanos, un neviens cits par to neuzzina. |
| `jotter.json` (3.5.5) | Ko uzrakstījāt par katru spēli, jūsu vērtējums, vai tā ir piesprausta un kad to pēdējoreiz mainījāt. Dzēstām piezīmēm paliek tikai laiks, lai vecāka kopija tās neatgrieztu. Nekas no tā nenonāk Steam vai kur citur. |
| `other_shops.json` (3.5.6) | Citu veikalu spēles, kā tās pēdējoreiz nolasītas: nosaukums, veikals, vai instalēta, jūsu stundas tur un par kurām sakritībām jums jau paziņots. Nekādu mapju un nekādu pierakstīšanās datu. Nekas no tā nenonāk Steam, veikalos vai kur citur. |
| `companions.json` (3.5.8) | Jūsu pievienotās programmas: nosaukums, fails, starta opcijas, mape, spēles un kas notiek beigās, kā arī startu un beigu vēsture. Paliek šajā datorā; tālruņi saņem tikai nosaukumus un stāvokļus. |
| `mod_watch.json` (3.5.9) | Jūsu darbnīcas modifikācijas: numurs, nosaukums, spēle, lielums, pēdējā izmaiņa, kopš kura laika kāda ir pazudusi un kurām ir kopija. Paliek šajā datorā; Steam tiek vaicāts tikai ar modifikāciju numuriem. Kopijas ir jūsu izvēlētajā mapē. |
| `languages/` (3.6.0) | Valodas, ko ielādējāt vēlāk. Programma tās ielādē no GitHub. Tur varat ielikt savus valodu failus, un atjauninājumi tos neaiztiek (3.6.5). |
| `downloads.json` (3.4.6) | Kuras spēles Steam ir lejupielādējis, ar lielumu, ilgumu un ātrumu, gadu, ja vien neizvēlaties citādi. Tas paliek šajā datorā; savienotie tālruņi to var apskatīt, ja vien to neizslēdzat. |
| `friend_status.json` (3.2.9) | Jūsu Steam statuss pirms izpildes, katram Steam kontam, lai tas atgrieztos arī pēc avārijas. Tas paliek šajā datorā. |
| `card_buy` / `steam_cache.db` (3.2.7) | Jūsu nozīmītes, to kārtis un cik trūkstošās maksā tirgū. |
| `game_news` / `steam_cache.db` (3.2.4) | jaunāko ierakstu virsraksti un pirmie vārdi par jūsu spēlēm. Iztukšota tā aizpildās no jauna; izlasīto atzīmes un zvaigznītes paliek. |
| `market_watch.json` (2.6.1) | Novērojumu saraksts / Cenas signāls |
| `own_games.json` (1.7.2) | jūsu pašu pēdējo minūšu spēles, lai nākamā programma tās neuzskatītu par citu ierīci |
| `eta_stats.json` | ko iemācījusies laika aplēse |
| `window_python.json` | kur logs bija pēdējoreiz (monitors, vieta, lielums, maksimizēts/pilnekrāns) |
| `first_seen.json` | kad spēle pirmoreiz parādījās (atdošanas aizsardzība) |
| `own_prices.json` | jūsu pašu cenas (mērķis “cena par stundu”) |
| `own_times.json` (1.6.4) | jūsu pašu iziešanas laiki |
| `rank_hunter.json` (1.9.5) | izmērītais kopējais spēles laiks un pēdējā Steam Ladder atbilde; jūsu vieta katrā skatīšanās reizē (2.9.2) |
| `free_watch.json`, `wishlist_alerts.json` | sarga un piedāvājumu signāla atmiņa |
| `release_calendar.json` (2.8.1) | iznākšanas kalendāra datumi, kas jau ziņots, apklusinātās spēles |
| `news_marks.json` (3.2.4) | Jūsu spēļu jaunumi: kurus ierakstus esat izlasījuši, spēles ar zvaigzni un paslēptās spēles |
| `perfect_games.json` (3.2.0) | spēles ar 100 % un to sasniegumu skaits, un kuras no tām tos zaudējušas |
| `free_live.json` (1.8.4) | atradumi tiešraidē un vēl neiznākušās bezmaksas pakotnes (Steam izmaiņu saraksts) |
| `phone_push.json` (1.8.8) | vēl gaidošie push ziņojumi, šodienas skaits un bezsaistes trauksmes laiks |
| `morning_report.json` (1.9.6) | Jūsu bibliotēkas attēls labrīta ziņojumam un pēdējais ziņojums |
| `messenger.json`, `messenger_post.json` (2.5.8) | Ziņapmaiņa: šī datora atslēgas un sarakstes, šifrētas, un aizzīmogotas vēstules, kas vēl gaida savu lasītāju |
| `rgb_restore.json` (2.0.9) | Vecais datora apgaismojums, lai tas varētu atgriezties; ir tikai tad, kamēr to vada programma |
| `steam_login_profile/phone_login.json` (2.0.3) | Pierakstīšanās Steam ar tālruni: glabāt šo pierakstīšanos šifrētu un pašai to atjaunot |
| `keys_redeemed.json` | aktivizētās atslēgas, **maskētas** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | tālvadības no tālruņa sertifikāts |
| `steam_idle.log` (+ daļas) | žurnāla fails |
| `self_destruct_….log` (2.6.6) | Pašiznīcināšanās režīms: avāriju žurnāli, viens katrai izpildei |
| `self_destruct_backup/` (2.6.6) | Pašiznīcināšanās režīms: iestatījumu, sarakstu un datubāzu kopijas no laika pirms pēdējiem trim startiem |
| `accounts/` (1.5.9) | nelietoto kontu saraksti un iestatījumi, viena mape katram kontam, noslēpumi šifrēti; `steam_backup/` glabā Steam iestatījumu rezerves kopijas. Pārcelšanās pakete satur tikai lietotā konta pierakstīšanās datus |
| `version_backups/`, `version_back_*.json` (2.2.0) | Pazemināšana: nokopēt iestatījumus un sarakstus pirms pazemināšanas |
| `screenshots/` (1.6.3) | dzēsto ekrānuzņēmumu rezerves kopijas (`shots_backup_dir` maina mapi). Darbnīcas priekšmetu nosaukumi tiek vaicāti Steam bez jūsu konta un glabāti kešatmiņā |
| `control_….json` (1.5.5) | kā komandrinda atrod darbojošos programmu (ports un vienreizēja atslēga, lasāma tikai jums, tiek dzēsta, kad programma beidzas) |
| `savegames/`, `collections_backup/` | rezerves kopijas, arī automātiskās (3.3.4) |
| `location.json` (katram lietotājam) | kura datu mape ir aktīva |

## Lasāmi, sakārtoti faili (1.1.7)

Visi JSON faili tiek saglabāti lasāmi, pa vienam ierakstam rindā, un ieraksti ir sakārtoti no A līdz Z un no 0 līdz bezgalībai (AppID pēc vērtības: 9, 10, 100). Jauns ieraksts, piemēram, tikko pārbaudīta spēle, nonāk savā vietā, nevis beigās. Saraksti, kuru secība ir svarīga (kolekciju kārtulas, meklēšanas rezultāti, laika līnijas), savu secību saglabā. Žurnāla fails netiek mainīts.

## Droša saglabāšana un atjaunošana (1.0.2)

- Katrs fails vispirms tiek ierakstīts pagaidu failā ar unikālu nosaukumu, pārbaudīts un tikai tad nomainīts. Avārija, strāvas pārtraukums vai pilns disks iepriekšējo versiju neskar.
- Pirms katras saglabāšanas pēdējā labā versija tiek paturēta kā `<file>.bak` (viena kopija katram failam). Ja startā fails ir bojāts, programma to automātiski atjauno no `.bak`, bojāto patur kā `<file>.corrupt` un jums to pasaka.
- Ja saglabāšana neizdodas (disks pilns, nav rakstīšanas tiesību), redzat skaidru ziņojumu – tas nekad netiek rādīts kā saglabāts.

## Kas kurp dodas

- Programma runā **tikai** ar Steam (veikals, kopiena, Web API) un – ja to lietojat – IsThereAnyDeal/SteamGridDB/SteamCardExchange/IGDB/ProtonDB/Steam Ladder un GitHub (atjauninājumu pārbaude).
- Ja atjauninājumiem izvēlaties push (1.8.5), arī ar ntfy.sh: tas redz jūsu IP adresi un programmas versiju. Neko citu no programmas tas nesaņem.
- Nekādas telemetrijas, nekāda konta pie mums, nekāda mākoņa.
- Tālvadība no tālruņa: tālrunis ↔ dators tieši, šifrēti.
- Tālvadība no tālruņa ceļā (2.1.6, tikai ja to iestatāt): aizzīmogotas ziņas iet caur jūsu pašu Cloudflare kontu. Cloudflare redz interneta adreses, laiku un lielumu, bet ne saturu.
- Internets un IP adreses (2.8.5): jautā Cloudflare, no kuras adreses nāk šis dators, un tikai tad, kamēr kāds skatās pārskatu datorā vai tālrunī. Nekas cits netiek sūtīts.
- Paziņojumi – tieši no tālruņa lietotnes (2.3.7): paziņojumi ir pēc izvēles. Lietotne pati jautā jūsu datoram, kas jauns. Tikai ja savā Cloudflare pastkastē ieliekat Apple push atslēgu, šī pastkaste glabā šī iPhone push adresi un Apple piegādā īsu, vispārīgu ziņu; spēļu nosaukumu tajā nav. Atsevišķā lietotne ntfy ir cits ceļš ar saviem noteikumiem.
- Ziņapmaiņa (2.5.8): katra ziņa tiek aizzīmogota sūtītājā ierīcē un atveras tikai saņēmējās (HPKE ar X25519 un AES-256, parakstīta ar Ed25519). To nevar izlasīt ne Cloudflare, ne – starp diviem tālruņiem – dators pa vidu. Dators redz, kas kam raksta un kad, un aptuveni cik daudz. Cloudflare redz tikai to, ka kaut kas iet garām.
- Programmas iestatījumi tālrunī (2.9.8): **Joprojām tikai datorā:** tabulas, pierakstīšanās, pogas, dizains un dažas lietas, kas varētu jūs izslēgt ārā. Paroles un atslēgas nekad neceļo, tālrunis redz tikai to, vai kāda ir saglabāta. Pārējais sekos soli pa solim.
- Ziņapmaiņa (2.9.5): ar vienādiem iestatījumiem visās ierīcēs tās, kas piedalās, cita citai pasaka savus iestatījumus, aizzīmogotus kā katru ziņu. Neviena nepiedalās bez “jā” pašā ierīcē. Kas piedalās, var mainīt iestatījumus arī pārējām, piemēram, kad tiek dzēstas vecās ziņas.
- Jaunumi uz Discord, Telegram, Home Assistant vai jūsu pašu adresi (2.6.0, tikai ja to iestatāt): ziņa turp dodas tieši no jūsu datora. Discord un Telegram to var izlasīt un redz jūsu IP adresi. Spēļu nosaukumus var izlaist.
- Bezmaksas spēles pie Epic, GOG un Prime Gaming (2.6.4, var izslēgt): programma lasa Epic, GOG un Amazon publiskās lapas bez pierakstīšanās un bez sīkfailiem. Veikali redz jūsu IP adresi; Epic un GOG saņem arī jūsu valsts divus burtus.
- Steam Replay (2.6.8, var izslēgt): atverot gada pārskatu, programma pajautā Steam jūsu Replay ar jūsu Steam pierakstīšanos vai jūsu Web API atslēgu. Pieprasījums iet tikai uz Steam, un no atbildes nekas netiek saglabāts.
- Fonta ielāde (3.6.1): programma failu no Google (fonts.gstatic.com un, ja tas pārcelts, fonts.google.com) paņem tikai tad, kad nospiežat “Ielādēt”. Google tad redz jūsu IP adresi un to, kurš fonts tas ir. Bez šī klikšķa nevienam nekas netiek jautāts.

## Noslēpumi

- **Steam parole:** nekad nav vajadzīga, nekad netiek saglabāta.
- **Visi pārējie noslēpumi** (API atslēga, tālruņa savienojums, MI atslēga, IsThereAnyDeal/SteamGridDB atslēga, atcerētā Steam pierakstīšanās): failā `config.json`, šifrēti ar AES-256-GCM (`sia1:…`). Galvenā atslēga atrodas sistēmas glabātavā (Windows DPAPI, macOS atslēgu saišķis, Linux Secret Service) vai, ja tādas nav, atslēgas failā, ko varat lasīt tikai jūs (`master_key.json`). Žurnāls atslēgas, sīkfailus un kodus paslēpj automātiski.
- **Jauns dators vai konts (1.3.6):** *Iestatījumi → Šifrēšana un pārcelšanās → Izveidot pārcelšanās pakotni*, izvēlieties paroli, nokopējiet datu mapi un pakotni, tad jaunajā datorā *Importēt pārcelšanās pakotni*.
- Nedodiet citiem `config.json` vai iestatījumu ekrānuzņēmumus.

## Izdzēst visu

Atinstalējiet programmu, tad izdzēsiet `Documents/Steam Idle Automation` un galvenās atslēgas mapi: Windows `%LOCALAPPDATA%\SteamIdleAutomation`, macOS `~/Library/Application Support/SteamIdleAutomation` (un atslēgu saišķa ierakstu `SteamIdleAutomation`), Linux `~/.config/SteamIdleAutomation`.

## Ieskatīties failā steam_cache.db (1.3.1)

`steam_cache.db` ir parasts SQLite fails, tāpēc to var atvērt jebkurš SQLite skatītājs. Labi der bezmaksas [DB Browser for SQLite](https://sqlitebrowser.org):

1. Instalējiet DB Browser for SQLite un izvēlieties *File → Open Database Read Only…*, tad kešatmiņas mapē izvēlieties `steam_cache.db` (*Iestatījumi → Kešatmiņas mape → Atvērt*). Tikai lasīšanas režīms ir drošs, kamēr programma darbojas.
2. Cilne *Browse Data*, tabula `docs`: `doc` ir kešatmiņa (piemēram, `steam_catalog`), `key` ir ieraksts (bieži AppID), `value` ir ieraksts kā JSON. Lai meklētu, rakstiet filtra rindā virs kolonnas, piemēram, `steam_catalog` zem `doc` un `620` zem `key`.
3. Tabula `doc_info` rāda, kad katra kešatmiņa pēdējoreiz mainīta, tabula `meta` – formāta versiju un katras kešatmiņas pēdējās atsvaidzināšanas laiku.
4. Cilne *Execute SQL* atbild uz jautājumiem, piemēram, `SELECT key, value FROM docs WHERE doc='prices_cache' LIMIT 50;`.
5. Labāk vienu vienkāršu failu? *Iestatījumi → Kešatmiņas pārvaldība → Eksportēt kā JSON* ieraksta izvēlēto kešatmiņu failā `<cache folder>\export\<cache>.json`. Nerediģējiet datubāzi, kamēr programma darbojas.
