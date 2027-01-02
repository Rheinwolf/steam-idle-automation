# Pogosta vprašanja in odpravljanje težav

## Vprašanja

**Ali lahko dobim prepoved (ban)?**
Samo idlanje je za Steam isto, kot če igra teče v ozadju. Valvov VAC je namenjen goljufanju v večigralskih igrah – zato so igre z zaščito proti goljufanju privzeto izvzete. Odklepanje dosežkov lahko krši pravila posameznih iger. Uporabljajte samo z lastnim računom in na lastno odgovornost.

**Ali mora biti igra nameščena?**
Ne. Koristna je samo *ena* nameščena igra, ker si program izposodi njen `steam_api64.dll` – in od 0.7.3 niti ta ni več potrebna (Steamov lastni `steamclient64.dll`).

**Ali lahko medtem normalno igram?**
Da. Od 0.7.2 se idlanje začasno ustavi, medtem ko igrate sami. Steam lahko prijateljem kaže, da »igrate« idlano igro. Od 1.5.2 tudi, medtem ko igrate na drugi napravi, npr. na Steam Decku.

**Ali lahko uporabljam več računov Steam?**
Da, od 1.5.9: *Nastavitve → Računi Steam* preklaplja med računi, ki si jih je Steam že zapomnil, brez gesla. Hkrati je prijavljen samo en račun, zato hkrati idla samo eden.

**Zakaj 30 iger in ne več?**
Steam dovoli 32 hkrati na račun. Pri 30 ostane prostor za vas.

**Ali mora računalnik ostati prižgan?**
Da, čas igranja šteje samo, dokler program teče. Ustavite in nadaljujte kadar koli – napredek je shranjen.

**Programa Flutter za računalnik ni več**
Njegova zadnja različica je v2.2.8 in ostane na voljo na [svoji strani](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Nameščeni izvod deluje naprej, vendar ne dobi več posodobitev. Nastavitve in napredek so skupni: namestite program iz te izdaje in nadaljujte. Aplikaciji za telefon ostaneta in izideta z vsako izdajo.

**Kam je šel program, ko se je okno zaprlo?**
Z možnostjo *Gumb X okna: Teci naprej ob uri* idla naprej in je kot majhna ikona v področju za obvestila desno spodaj v opravilni vrstici (morda za puščico ^). Kliknite jo za pregled, v meniju pa spet odprite okno ali izberite *Izhod*. Spremenite pod *Nastavitve → Dodatki*.

**Napaka ali varnostna težava?**
Napake: pišite nam, glejte [Pomoč in stik](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/sl/SUPPORT.md). Varnostne težave: sporočite jih zasebno, glejte [varnostno politiko](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/sl/SECURITY.md).

**Ali lahko Claude, ChatGPT ali drugo UI vprašam o napredku?**
Da: *Nastavitve → Pomočniki UI (MCP)*, glejte [Pomočniki UI](sl-AI-Assistants).

**Katere jezike govori program?**
Program Python jih govori 17: angleščino, nemščino, francoščino, španščino, italijanščino, portugalščino (Brazilija), nizozemščino, poljščino, ruščino, ukrajinščino, turščino, japonščino, kitajščino (poenostavljeno in tradicionalno), korejščino, arabščino in hindijščino (1.4.0). Z *Nastavitve → Jezik: Samodejno / sistem* sledi jeziku prikaza Windows, če tega jezika ni, pa uporabi angleščino. Sprememba velja po novem zagonu. **Premislite si lahko kadar koli:** pod »Nastavitve → Jeziki → Upravljaj jezike« z enim klikom prenesete še več jezikov ali odstranite tiste, ki jih ne potrebujete, brez nove namestitve in brez skrbnika. Jezik, ki je izbran, a manjka, se prenese sam; to je mogoče izklopiti. (3.6.0) **40 jezikov namesto 17:** program zdaj govori tudi Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Enako aplikaciji za Android in iPhone ter razširitev brskalnika, vsak jezik pa ima svoj README. (3.6.3) **Vstavite in je tu:** datoteko jezika dajte v `languages` ali pisavo v `fonts` in po naslednjem zagonu jo lahko izberete. Izbrišite jo in je ni več. Ničesar drugega ni treba spreminjati. (3.6.5)

## Težave

| Težava | Rešitev |
|---|---|
| Dve dejavnosti v živo na iPhonu, ena je zamrznjena | Enkrat odprite aplikacijo, pa stara izgine. (3.9.9) |
| Kupi manjkajoče karte: cena neznana | Računalnik zdaj po malem bere cene vseh ustreznih naborov, naj bo telefon odprt ali ne. Sprašuje dovolj počasi za Steam, zato dolg seznam traja nekaj ur, po ponovnem zagonu pa nadaljuje, kjer se je ustavil. (3.9.8) |
| Okna po vklopu monitorja ni mogoče premakniti | Po približno treh sekundah se vrne samo. Če se ne: Esc, nato Windows + puščica levo. (3.9.4) |
| Okno prekriva ves zaslon | **Zapusti celozaslonski način** – Nazaj v okno: ta gumb, F11, Esc, dvojni klik na naslovno vrstico ali povlecite naslovno vrstico. (3.7.7) |
| Preizkus v Steamu ne pokaže ničesar | Ali Steam teče in je prijavljen? Isti uporabnik Windows? Poglejte na zavihek 📜 Dnevnik. |
| »Steam init failed« (izhodna koda 3) | Steam ne teče ali pa ta igra zagon zavrne (nekatere igre). Preskoči se. |
| »Težava z DLL« (izhodna koda 2) | Steamov `steamclient64.dll` ni najden → v nastavitvah preverite mapo Steam ali pa `steam_library` preklopite na `game` in namestite katero koli majhno igro Steam. |
| Samo ~600 iger namesto vseh | Posodobite na 0.5.4 ali novejšo (Steamov novi razdeljeni appinfo). Za polno točnost dodajte ključ API. |
| Časi igranja so videti previsoki | Samo prikaz – popravljeno v 0.7.9. Steamovo število je pravilno. |
| Brezplačni paketi: »rate limited« | Steamova omejitev (≈30 na 90 min). Program počaka sam. |
| Brezplačni paketi: HTTP 403 | Paket je za vaš račun ali regijo blokiran; preskoči se. Če spodletijo *vsi*: prijavite se znova. |
| Okno za prijavo se takoj zapre | Posodobitev Edga/Chroma; poskusite znova ali z drugim brskalnikom. |
| Okno zamrzne pri *Preveri posodobitve* (Python, 1.2.5–1.4.3) | Popravljeno v 1.4.4. Različico 1.4.4 enkrat namestite z namestitvijo za Windows s strani izdaj (ne prek okna za posodobitve). |
| Preverjanje po profilu Steam se pri moji knjižnici vedno znova začne od začetka | Popravljeno v 1.4.6: odgovori ostanejo sveži najmanj 7 dni. *Videzi in nastavitve → Predpomnilnik in katalog Steam* ③ pokaže obe stopnji. |
| Število dosežkov je med tekom previsoko (Python, do 2.1.7) | Popravljeno v 2.1.8. Napačno število je bilo samo prikazano, nič dodatnega se ni odklenilo. |
| Predpomnilnik »podatki o aplikacijah« ima samo nekaj deset vnosov | Običajno: polni se samo po potrebi, ob prevzemanju brezplačnih paketov, za aplikacije, pri katerih katalog Steam ne zna odgovoriti. |
| Telefon se ne more povezati | Isti Wi-Fi? Dovoljeno v požarnem zidu? Je upravljanje s telefonom vklopljeno? Pravi naslov (ne 127.0.0.1)? Na poti: *Zdoma: prek Cloudflara (brez VPN-ja)* / Tailscale. |
| Brskalnik opozarja na potrdilo | Pričakovano (doma narejeno potrdilo). Enkrat nadaljujte. |
| Defender / SmartScreen / protivirusni program opozarja (»Trojan«, »Wacatac«) | Lažni alarm: program ni podpisan in je zapakiran s PyInstallerjem. Prenašajte samo z uradne strani Releases in primerjajte tam prikazani SHA-256. Nato ga v Varnosti sistema Windows *dovolite* in prijavite na [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: »aplikacija je poškodovana« | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Dnevniki

Zavihek 📜 Dnevnik → *Odpri datoteko dnevnika*. Za vsak korak raven nastavite na *Vse* (`debug_log_level: all`). Skrivnosti so samodejno skrite, zato lahko izseke dnevnika pošljete zraven, glejte [Pomoč in stik](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/sl/SUPPORT.md).
