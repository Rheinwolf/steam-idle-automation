# BUJ un problēmu risināšana

## Jautājumi

**Vai mani var bloķēt?**
Pati idlošana ir tas pats, ko Steam redz, kad spēle darbojas fonā. Valve VAC ir domāts krāpšanai daudzspēlētāju spēlēs – tāpēc spēles ar pretkrāpšanas aizsardzību pēc noklusējuma ir izslēgtas. Sasniegumu atbloķēšana var pārkāpt atsevišķu spēļu noteikumus. Lietojiet tikai ar savu kontu, uz savu atbildību.

**Vai spēlei jābūt instalētai?**
Nē. Noder tikai *viena* instalēta spēle, jo no tās tiek aizņemts `steam_api64.dll` – un kopš 0.7.3 pat to vairs nevajag (paša Steam `steamclient64.dll`).

**Vai pa to laiku varu normāli spēlēt?**
Jā. Kopš 0.7.2 idlošana pauzē, kamēr spēlējat paši. Steam draugiem idloto spēli var rādīt kā “spēlē”. Kopš 1.5.2 arī tad, kad spēlējat citā ierīcē, piem., Steam Deck.

**Vai varu lietot vairākus Steam kontus?**
Jā, kopš 1.5.9: *Iestatījumi → Steam konti* pārslēdz starp kontiem, ko Steam jau atceras, bez paroles. Vienlaikus pierakstīts ir tikai viens konts, tāpēc vienlaikus idlo tikai viens.

**Kāpēc 30 spēles un ne vairāk?**
Steam vienam kontam atļauj 32 reizē. 30 atstāj vietu jums.

**Vai datoram jāpaliek ieslēgtam?**
Jā, spēles laiks skaitās tikai tad, kamēr programma darbojas. Apturiet un turpiniet, kad vien gribat – progress tiek saglabāts.

**Flutter programma datoram ir beigusies**
Tās pēdējā versija ir v2.2.8, un tā paliek pieejama [atsevišķā lapā](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Instalēta kopija darbojas tālāk, bet atjauninājumus vairs nesaņem. Iestatījumi un progress ir kopīgi: instalējiet programmu no šī laidiena un turpiniet. Tālruņa lietotnes paliek un nāk ar katru laidienu.

**Kur palika programma, kad to aizvēru?**
Ar *Loga poga X: Turpināt darboties blakus pulkstenim* tā idlo tālāk un sēž kā maza ikona paziņojumu apgabalā uzdevumjoslas labajā apakšējā stūrī (varbūt aiz bultiņas ^). Noklikšķiniet uz tās, lai redzētu pārskatu, vai izvēlnē atkal atveriet logu vai izvēlieties *Iziet*. Maināms sadaļā *Iestatījumi → Papildinājumi*.

**Atradu kļūdu / drošības problēmu.**
Kļūdas: rakstiet mums, skatiet [Palīdzība un saziņa](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/lv/SUPPORT.md). Drošības problēmas: ziņojiet privāti, skatiet [drošības politiku](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/lv/SECURITY.md).

**Vai par progresu varu jautāt Claude, ChatGPT vai citam MI?**
Jā: *Iestatījumi → MI asistenti (MCP)*, skatiet [MI asistenti](lv-AI-Assistants).

**Kādās valodās programma runā?**
Python programma runā 17 valodās: angļu, vācu, franču, spāņu, itāļu, portugāļu (Brazīlija), nīderlandiešu, poļu, krievu, ukraiņu, turku, japāņu, ķīniešu (vienkāršotā un tradicionālā), korejiešu, arābu un hindi (1.4.0). Ar *Iestatījumi → Valoda: Automātiski / sistēma* tā seko Windows attēlojuma valodai un lieto angļu, ja tās valodas nav. Izmaiņa stājas spēkā pēc restartēšanas. **Pārdomājiet jebkurā laikā:** sadaļā “Iestatījumi → Valodas → Pārvaldīt valodas” ar vienu klikšķi ielādējat vēl valodas vai noņemat tās, ko nevajag, bez jauna instalētāja un bez administratora. Valoda, kas ir izvēlēta, bet trūkst, tiek ielādēta pati; to var izslēgt. (3.6.0) **40 valodas, nevis 17:** programma tagad runā arī Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Tāpat arī lietotnes Android un iPhone un pārlūka paplašinājums, un katrai valodai ir savs README. (3.6.3) **Ielieciet, un tā ir klāt:** ielieciet valodas failu mapē `languages` vai fontu mapē `fonts`, un pēc nākamā starta to varat izvēlēties. Izdzēsiet, un tās vairs nav. Nekas cits nav jāmaina. (3.6.5)

## Problēmas

| Problēma | Risinājums |
|---|---|
| Divas Live Activity iPhone tālrunī, un viena ir sastingusi | Vienreiz atveriet lietotni, un vecā pazudīs. (3.9.9) |
| Pirkt trūkstošās kārtis: cena nav zināma | Dators tagad pamazām nolasa visu atbilstošo komplektu cenas neatkarīgi no tā, vai tālrunis ir atvērts. Tas jautā pietiekami lēni priekš Steam, tāpēc garš saraksts prasa dažas stundas, un pēc restartēšanas tas turpina, kur apstājās. (3.9.8) |
| Pēc monitora ieslēgšanas logu nevar pārvietot | Tas pats atgriežas pēc aptuveni trim sekundēm. Ja ne: Esc, pēc tam Windows + kreisā bultiņa. (3.9.4) |
| Logs aizņem visu ekrānu | **Iziet no pilnekrāna** – atpakaļ uz logu: šī poga, F11, Esc, dubultklikšķis uz virsraksta joslas vai virsraksta joslas pavilkšana. (3.7.7) |
| Pārbaude programmā Steam neko nerāda | Vai Steam darbojas un ir pierakstīts? Tas pats Windows lietotājs? Ieskatieties cilnē 📜 Žurnāls. |
| “Steam init failed” (izejas kods 3) | Steam nedarbojas, vai šī spēle to noraida (dažas spēles). Tā tiek izlaista. |
| “DLL problem” (izejas kods 2) | Steam `steamclient64.dll` nav atrasts → iestatījumos pārbaudiet Steam mapi vai pārslēdziet `steam_library` uz `game` un instalējiet jebkuru mazu Steam spēli. |
| Tikai ~600 spēļu, nevis visas | Atjauniniet uz 0.5.4+ (jaunās Steam appinfo daļas). Pilnai precizitātei pievienojiet API atslēgu. |
| Spēles laiki izskatās par lieli | Tikai attēlojums – salabots versijā 0.7.9. Paša Steam skaitlis ir pareizs. |
| Bezmaksas pakotnes: “ierobežots” | Steam ierobežojums (≈30 pa 90 min). Programma pagaida pati. |
| Bezmaksas pakotnes: HTTP 403 | Pakotne jūsu kontam/reģionam ir bloķēta; tā tiek izlaista. Ja neizdodas *visas*: pierakstieties no jauna. |
| Pierakstīšanās logs uzreiz aizveras | Edge/Chrome atjauninājums; mēģiniet vēlreiz vai ar citu pārlūku. |
| Logs sastingst pie *Meklēt atjauninājumus* (Python, 1.2.5–1.4.3) | Salabots versijā 1.4.4. Instalējiet 1.4.4 vienreiz ar Windows instalētāju no laidiena lapas (ne caur atjauninājumu logu). |
| Steam profila pārbaude manā bibliotēkā atkal un atkal sākas no gala | Salabots versijā 1.4.6: atbildes paliek svaigas vismaz 7 dienas. *Motīvi un iestatījumi → Kešatmiņa un Steam katalogs* ③ rāda abus posmus. |
| Izpildes laikā sasniegumu skaits par lielu (Python, līdz 2.1.7) | Salabots versijā 2.1.8. Nepareizais skaitlis tika tikai rādīts, nekas lieks netika atbloķēts. |
| Kešatmiņā “Programmu dati” ir tikai daži desmiti ierakstu | Normāli: tā pildās tikai pēc vajadzības, aktivizējot bezmaksas pakotnes, programmām, par kurām Steam katalogs nevar atbildēt. |
| Tālrunis nevar savienoties | Tas pats Wi-Fi? Ugunsmūris atļauj? Tālvadība ieslēgta? Pareizā adrese (ne 127.0.0.1)? Ceļā: *Ceļā: caur Cloudflare (bez VPN)* / Tailscale. |
| Pārlūks brīdina par sertifikātu | Tā jābūt (pašu izveidots sertifikāts). Vienreiz turpiniet. |
| Defender / SmartScreen / antivīruss brīdina (“Trojan”, “Wacatac”) | Viltus trauksme: programma nav parakstīta un ir iepakota ar PyInstaller. Lejupielādējiet tikai no oficiālās laidienu lapas un salīdziniet tur redzamo SHA-256. Tad sadaļā “Windows drošība” to *atļaujiet* un ziņojiet vietnē [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: “programma ir bojāta” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Žurnāli

Cilne 📜 Žurnāls → *Atvērt žurnāla failu*. Lai redzētu katru soli, iestatiet līmeni *Viss* (`debug_log_level: all`). Noslēpumi tiek paslēpti automātiski, tāpēc žurnāla fragmentus varat sūtīt līdzi, skatiet [Palīdzība un saziņa](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/lv/SUPPORT.md).
