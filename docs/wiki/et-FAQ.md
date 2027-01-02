# KKK ja veaotsing

## Küsimused

**Kas mind võidakse blokeerida?**
Idlemine ise on Steami jaoks sama, mis taustal käiv mäng. Valve’i VAC on petmise vastu mitmikmängudes – seepärast on pettusevastase kaitsega mängud vaikimisi välistatud. Saavutuste avamine võib rikkuda üksikute mängude reegleid. Kasutage seda ainult oma kontoga ja omal vastutusel.

**Kas mäng peab olema installitud?**
Ei. Kasu on ainult *ühest* installitud mängust, sest selle `steam_api64.dll` laenatakse – ja alates 0.7.3 pole enam sedagi vaja (Steami enda `steamclient64.dll`).

**Kas ma saan vahepeal tavaliselt mängida?**
Jah. Alates 0.7.2 jääb idlemine pausile, kui te ise mängite. Steam võib sõpradele näidata, et te idletavat mängu „mängite“. Alates 1.5.2 ka siis, kui mängite teises seadmes, nt Steam Deckil.

**Kas saan kasutada mitut Steami kontot?**
Jah, alates 1.5.9: *Sätted → Steami kontod* vahetab kontosid, mida Steam juba mäletab, ilma paroolita. Korraga on sisse logitud ainult üks konto, nii et korraga idleb ainult üks.

**Miks 30 mängu ja mitte rohkem?**
Steam lubab konto kohta 32 korraga. 30 jätab teile ruumi.

**Kas arvuti peab sees olema?**
Jah, mänguaeg loeb ainult siis, kui programm käib. Peatage ja jätkake igal ajal – edenemine salvestatakse.

**Arvuti Flutteri programm on lõppenud**
Selle viimane versioon on v2.2.8 ja jääb saadavale [omaette lehel](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Installitud koopia töötab edasi, kuid värskendusi enam ei saa. Sätted ja edenemine on ühised: installige selle väljalaske programm ja jätkake. Telefonirakendused jäävad ja tulevad iga väljalaskega.

**Kuhu programm sulgemisel kadus?**
Valikuga *Akna nupp X: Jää kella kõrvale käima* idleb see edasi ja on väikese ikoonina teavitusalal tegumiriba paremas alanurgas (võib-olla ^ noole taga). Klõpsake seda ülevaate nägemiseks, menüüst saate akna uuesti avada või valida *Välju*. Muutke seda jaotises *Sätted → Lisad*.

**Leidsin vea / turvaprobleemi.**
Vead: kirjutage meile, vt [Abi ja kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/et/SUPPORT.md). Turvaprobleemid: teatage neist privaatselt, vt [turvapoliitika](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/et/SECURITY.md).

**Kas saan Claude’ilt, ChatGPT-lt või mõnelt teiselt AI-lt edenemise kohta küsida?**
Jah: *Sätted → AI-abilised (MCP)*, vt [AI-abilised](et-AI-Assistants).

**Mis keeli programm räägib?**
Pythoni programm räägib 17 keelt: inglise, saksa, prantsuse, hispaania, itaalia, portugali (Brasiilia), hollandi, poola, vene, ukraina, türgi, jaapani, hiina (lihtsustatud ja traditsiooniline), korea, araabia ja hindi (1.4.0). Automaatse keelevalikuga sätetes järgib see Windowsi kuvakeelt ja kasutab inglise keelt, kui seda keelt pole. Muudatus mõjub pärast taaskäivitamist. **Mõelge ümber igal ajal:** jaotises „Sätted → Keeled → Halda keeli“ toote ühe klõpsuga keeli juurde või eemaldate need, mida te ei vaja, ilma uue Setupi ja administraatorita. Keel, mis on valitud, aga puudub, tuuakse ise; selle saab välja lülitada. (3.6.0) **17 keele asemel 40:** programm räägib nüüd ka Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Samuti Androidi ja iPhone’i rakendused ja brauserilaiendus ning igal keelel on oma README. (3.6.3) **Pange sisse ja ongi olemas:** pange keelefail kausta `languages` või font kausta `fonts` ja pärast järgmist käivitamist saate selle valida. Kustutage see ja seda enam pole. Midagi muud pole vaja muuta. (3.6.5)

## Probleemid

| Probleem | Lahendus |
|---|---|
| iPhone’is on kaks reaalajas tegevust ja üks on tardunud | Avage rakendus üks kord, siis vana kaob. (3.9.9) |
| Osta puuduvad kaardid: hind teadmata | Arvuti loeb nüüd kõigi sobivate komplektide hinnad vähehaaval, olenemata sellest, kas telefon on avatud. See küsib Steami jaoks piisavalt aeglaselt, nii et pikk loend võtab mõne tunni, ja pärast taaskäivitamist jätkab see sealt, kus pooleli jäi. (3.9.8) |
| Akent ei saa pärast monitori sisselülitamist liigutada | See tuleb umbes kolme sekundi pärast ise tagasi. Kui ei tule: Esc, siis Windows + vasak nool. (3.9.4) |
| Aken katab kogu ekraani | **Välju täisekraanist** – Tagasi aknasse: see nupp, F11, Esc, topeltklõps tiitliribal või tõmmake tiitliriba. (3.7.7) |
| Test ei näita Steamis midagi | Kas Steam käib ja on sisse logitud? Sama Windowsi kasutaja? Vaadake 📜 Logi vahekaarti. |
| „Steam init failed“ (väljumiskood 3) | Steam ei käi või see mäng keeldub (mõned mängud). See jäetakse vahele. |
| „DLL problem“ (väljumiskood 2) | Steami `steamclient64.dll` ei leitud → kontrollige sätetes Steami kausta või seadke `steam_library` väärtusele `game` ja installige mõni väike Steami mäng. |
| Kõigi asemel ainult ~600 mängu | Värskendage versioonile 0.5.4+ (Steami uued appinfo osad). Täieliku täpsuse jaoks lisage API võti. |
| Mänguajad tunduvad liiga suured | Ainult kuva – parandatud versioonis 0.7.9. Steami enda arv on õige. |
| Tasuta paketid: „rate limited“ | Steami piirang (≈30 iga 90 min kohta). Programm ootab ise. |
| Tasuta paketid: HTTP 403 | Pakett on teie konto/piirkonna jaoks blokeeritud; see jäetakse vahele. Kui *kõik* ebaõnnestuvad: logige uuesti sisse. |
| Sisselogimisaken sulgub kohe | Edge’i/Chrome’i värskendus; proovige uuesti või mõne teise brauseriga. |
| Aken hangub valikul *Otsi värskendusi* (Python, 1.2.5–1.4.3) | Parandatud versioonis 1.4.4. Installige 1.4.4 üks kord väljalaske lehelt Windowsi Setupiga (mitte värskenduse aknast). |
| Steami profiili kontroll algab minu teegis üha otsast peale | Parandatud versioonis 1.4.6: vastused püsivad värsked vähemalt 7 päeva. Vahemälu ja Steami kataloogi jaotis ③ teemade ja sätete lehel näitab mõlemat etappi. |
| Saavutuste arv käituse ajal liiga suur (Python, kuni 2.1.7) | Parandatud versioonis 2.1.8. Vale arvu ainult näidati, midagi üleliigset ei avatud. |
| Vahemälus „App details“ on ainult mõnikümmend kirjet | Tavaline: see täitub ainult vajadusel tasuta pakettide lunastamisel rakendustega, mille kohta Steami kataloog vastata ei saa. |
| Telefon ei saa ühendust | Sama Wi-Fi? Tulemüüris lubatud? Kaugjuhtimine sees? Õige aadress (mitte 127.0.0.1)? Teel olles: Cloudflare’i kaudu (ilma VPN-ita) / Tailscale. |
| Brauser hoiatab sertifikaadi pärast | Ootuspärane (omatehtud sertifikaat). Jätkake üks kord. |
| Defender / SmartScreen / viirusetõrje hoiatab („Trojan“, „Wacatac“) | Valehäire: programm pole koodiallkirjaga ja on pakitud PyInstalleriga. Laadige alla ainult ametlikult väljalasete lehelt ja võrrelge seal näidatud SHA-256 summat. Seejärel valige Windowsi turbes *Luba* ja teatage sellest lehel [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: „app is damaged“ | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Logid

📜 Logi vahekaart → *Ava logifail*. Iga sammu nägemiseks seadke tasemeks *Kõik* (`debug_log_level: all`). Saladused peidetakse automaatselt, nii et võite logilõike kaasa saata, vt [Abi ja kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/et/SUPPORT.md).
