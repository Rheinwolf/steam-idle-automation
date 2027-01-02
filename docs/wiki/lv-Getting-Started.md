# Pirmie soļi

## Pirmais starts 4 soļos

1. **Palaidiet Steam** un pierakstieties.
2. **Palaidiet Steam Idle Automation.** Jūsu konts tiek atrasts automātiski (`loginusers.vdf`), un bibliotēka ielādējas no Steam vietējās kešatmiņas – API atslēgu nevajag.
3. **Pārbaude:** noklikšķiniet uz **Tests (2 min)**. Jūsu Steam draugu sarakstā tagad jābūt redzamam, ka spēlējat “Spacewar” (AppID 480, Valve bezmaksas testa spēle). Ja tā ir, viss darbojas.
4. **Sākums:** izvēlieties ⏱ **Spēles laiks** vai 🏆 **Sasniegumi** un noklikšķiniet uz **▶ Sākt**.

Logu varat aizvērt jebkurā brīdī. Darbojošās spēles beidzas tīri, un nākamais starts turpina tur, kur palikāt.

## Iestatīšanas palīgs: soli pa solim cauri svarīgākajiem iestatījumiem (2.9.1)

- **Pirmajā startā** tas uzdod pa vienam jautājumam deviņos īsos soļos: valoda, Steam konts, spēles laiks, izskats, tālrunis, MI, attēli un tas, ko dara loga aizvēršana. Labi ieteikumi jau ir izvēlēti vai atzīmēti ar “ieteicams”.
- **Nekas nav obligāts:** “Izlaist” to aizver jebkurā laikā, un visu vēlāk var mainīt iestatījumos. Tie, kas programmu jau lieto, netiek traucēti. To vienmēr atradīsiet iestatījumu grupā “Vispārīgi”.

## Cilnes

| Cilne | Kas tur ir |
|---|---|
| 📊 Pārskats | spēles laika un sasniegumu saraksti, progress, atlikušais laiks, sākt/apturēt |
| 🎁 Bezmaksas pakotnes | meklēt un aktivizēt bezmaksas pakotnes, vēlmju saraksts, atslēgas |
| ⚙ Iestatījumi | viss pielāgojamais un rīki (saglabājumi, vieta diskā, kolekcijas …) |
| 📜 Žurnāls | ko programma pašlaik dara, žurnāla fails, žurnāla robežas |

## Ar API atslēgu vai bez?

| | bez atslēgas (vietēji) | ar atslēgu *(ieteicams)* |
|---|---|---|
| Instalēšana | nav | bezmaksas atslēga, 1 minūte |
| Privāts profils | darbojas | *Game details* jābūt publiskam |
| Spēles laiki | tie, kas sinhronizēti šajā datorā | precīzi spēles laiki no mākoņa, no visiem datoriem |
| Sasniegumu skaiti | tikai spēles, kas Steam ir kešatmiņā | katra spēle, uzreiz |
| Idlošana / atbloķēšana | vienādi | vienādi |

**Kā dabūt atslēgu:** atveriet <https://steamcommunity.com/dev/apikey>, pierakstieties, kā domēnu ierakstiet `localhost`, atzīmējiet rūtiņu, noklikšķiniet uz **Register**. Nokopējiet 32 zīmju atslēgu sadaļā *Iestatījumi → API atslēga*, noklikšķiniet uz **Saglabāt**. Jūsu 17 ciparu SteamID64 tiek ierakstīts pats.

> 🔐 Izturieties pret atslēgu kā pret paroli: nekad nelieciet to sarakstē vai ekrānuzņēmumā.

## Labi pirmie iestatījumi

- **Mērķa spēles laiks:** cik stundu jāsasniedz katrai spēlei (piem., 26). Spēles, kas jau ir virs tā, tiek izlaistas.
- **Spēles reizē:** līdz 30 (Steam vienam kontam atļauj 32; programma 2 atstāj brīvas jums).
- **Izņēmumu saraksts:** atstājiet tajā spēles ar pretkrāpšanas aizsardzību.

Sīkāk par katru lauku: [Iestatījumu uzziņa](lv-Settings-Reference).

## Dzīvais mezgls pārskatā (4.0.0)

- **Viens skatiens pasaka, kas darbojas:** katra darbojošā spēle ir gaismas punkts, kas ceļo pa tērauda stieplēm, oranžs stundām un zils sasniegumiem. Zaļš punkts ir ceļā, kamēr tiek pievienotas bezmaksas pakotnes. Kamēr kaut kas darbojas, telpā šūpojas arī pats mezgls; kad nekas nedarbojas, tas stāv kā auksts tērauds un nepatērē skaitļošanas jaudu.
- **Jaunumi kā gaisma:** katrs jauns sasniegums vienreiz sūta cauri visam mezglam zilu gaismas gredzenu, katra jauna bezmaksas pakotne – zaļu.
- **Izlemjat jūs:** iestatījumos sadaļā “Dizains” mezgls var kustēties, stāvēt uz vietas vai būt izslēgts. Mazā logā tas pārceļas uz flīzi “Pašlaik darbojas”, tāpēc saraksts nezaudē nevienu rindu.

## Jaunais logs darbojas plūstoši (2.0.7)

- **Dizaini un lapas:** jauns dizains vairs nesasaldē logu. Redzamais mainās uzreiz, pārējais seko. Lapas un izvēlnes atveras bez lēnas animācijas, un lielas iestatījumu grupas uzbūvējas pamazām.
- **Skrejošā gaisma:** lēna komēta tagad slīd vienmērīgi, nevis rāvieniem.
- **Saraksti:** visas darbojošās spēles ir zaļas. Klikšķis tukšā vietā noņem atzīmi, un atzīme paliek pie savas spēles, kad saraksts kļūst īsāks vai garāks. Enter atver atzīmēto spēli, spēles izvēlne pasaka, ja trūkst licences, un AppID kopēšana tiek apstiprināta.
