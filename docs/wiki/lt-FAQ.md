# DUK ir trikčių šalinimas

## Klausimai

**Ar mane gali užblokuoti?**
Pats idlinimas Steam atrodo taip pat, kaip fone veikiantis žaidimas. Valve VAC skirta sukčiavimui kelių žaidėjų žaidimuose – todėl žaidimai su apsauga nuo sukčiavimo iš pradžių neįtraukti. Pasiekimų atrakinimas gali pažeisti pavienių žaidimų taisykles. Naudokite tik su savo paskyra ir savo rizika.

**Ar žaidimas turi būti įdiegtas?**
Ne. Praverčia tik *vienas* įdiegtas žaidimas, nes iš jo pasiskolinamas `steam_api64.dll` – o nuo 0.7.3 nebereikia net ir to (naudojamas pačios Steam `steamclient64.dll`).

**Ar tuo metu galiu žaisti kaip įprastai?**
Taip. Nuo 0.7.2 idlinimas pristabdomas, kol žaidžiate patys. Draugams Steam idlinamą žaidimą gali rodyti kaip žaidžiamą. Nuo 1.5.2 taip pat ir kol žaidžiate kitame įrenginyje, pvz., Steam Deck.

**Ar galiu naudoti kelias Steam paskyras?**
Taip, nuo 1.5.9: *Nustatymai → Steam paskyros* perjungia paskyras, kurias Steam jau prisimena, be slaptažodžio. Vienu metu prisijungta tik viena paskyra, todėl ir idlina tik viena.

**Kodėl 30 žaidimų, o ne daugiau?**
Steam vienai paskyrai leidžia 32 vienu metu. 30 palieka vietos jums.

**Ar kompiuteris turi būti įjungtas?**
Taip, žaidimo laikas skaičiuojamas tik tol, kol programa veikia. Sustabdykite ir tęskite bet kada – pažanga išsaugoma.

**Kompiuterio Flutter programa baigėsi**
Paskutinė jos versija yra v2.2.8 ir lieka pasiekiama [atskirame puslapyje](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Įdiegta kopija veikia toliau, bet naujinimų nebegauna. Nustatymai ir pažanga bendri: įdiekite programą iš šio leidimo ir tęskite. Telefono programėlės lieka ir pasirodo su kiekvienu leidimu.

**Kur dingo programa, kai ją uždariau?**
Nustačius *Lango mygtukas X: Veikti toliau prie laikrodžio*, ji idlina toliau ir tupi kaip maža piktograma pranešimų srityje, užduočių juostos apačioje dešinėje (gal už rodyklės ^). Spustelėkite ją ir matysite apžvalgą, o per meniu vėl atidarysite langą arba pasirinksite *Išeiti*. Keičiama skiltyje *Nustatymai → Priedai*.

**Radau klaidą ar saugumo spragą.**
Klaidos: parašykite mums, žr. [Pagalba ir kontaktai](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/lt/SUPPORT.md). Saugumo spragos: praneškite privačiai, žr. [saugumo politiką](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/lt/SECURITY.md).

**Ar galiu apie pažangą paklausti Claude, ChatGPT ar kito DI?**
Taip: *Nustatymai → DI asistentai (MCP)*, žr. [DI asistentai](lt-AI-Assistants).

**Kokiomis kalbomis kalba programa?**
Python programa kalba 17: anglų, vokiečių, prancūzų, ispanų, italų, portugalų (Brazilija), olandų, lenkų, rusų, ukrainiečių, turkų, japonų, kinų (supaprastinta ir tradicinė), korėjiečių, arabų ir hindi (1.4.0). Su *Nustatymai → Kalba: Automatiškai / sistema* ji seka Windows rodymo kalbą, o jei tos kalbos nėra, naudoja anglų. Pakeitimas galioja paleidus iš naujo. **Persigalvoti galima bet kada:** skiltyje „Nustatymai → Kalbos → Tvarkyti kalbas …“ vienu spustelėjimu parsisiųsite daugiau kalbų arba pašalinsite nereikalingas, be naujo Setup ir be administratoriaus. Pasirinkta, bet trūkstama kalba parsiunčiama savaime; tai galima išjungti. (3.6.0) **41 kalbos vietoj 17:** programa dabar kalba ir Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Taip pat ir programėlės Android bei iPhone telefonams ir naršyklės plėtinys, o kiekviena kalba turi savo README. (3.6.3) **Įdėjote – ir yra:** įdėkite kalbos failą į `languages` arba šriftą į `fonts`, ir kitą kartą paleidę galėsite jį pasirinkti. Ištrynėte – ir nebėra. Nieko kito keisti nereikia. (3.6.5)

## Bėdos

| Bėda | Sprendimas |
|---|---|
| Dvi Live Activity iPhone telefone, o viena sustingusi | Kartą atidarykite programėlę, ir sena dings. (3.9.9) |
| Pirkti trūkstamas korteles: kaina nežinoma | Kompiuteris dabar po truputį skaito visų tinkamų rinkinių kainas, nesvarbu, ar telefonas atidarytas. Steam jis klausia pakankamai lėtai, todėl ilgas sąrašas trunka kelias valandas, o paleistas iš naujo tęsia ten, kur sustojo. (3.9.8) |
| Įjungus monitorių, lango negalima patraukti | Maždaug po trijų sekundžių jis grįžta pats. Jei ne: Esc, tada Windows + rodyklė kairėn. (3.9.4) |
| Langas dengia visą ekraną | **Išeiti iš viso ekrano** – atgal į langą: šis mygtukas, F11, Esc, dvigubas antraštės juostos spustelėjimas arba jos patempimas. (3.7.7) |
| Bandymas programoje Steam nieko nerodo | Ar Steam veikia ir prisijungta? Ar tas pats Windows naudotojas? Pažiūrėkite kortelėje 📜 Žurnalas. |
| „Steam init failed“ (užbaigimo kodas 3) | Steam neveikia arba šio žaidimo nepaleidžia (taip būna su kai kuriais). Jis praleidžiamas. |
| „DLL problem“ (užbaigimo kodas 2) | Nerastas Steam `steamclient64.dll` → nustatymuose patikrinkite Steam aplanką arba perjunkite `steam_library` į `game` ir įdiekite bet kurį mažą Steam žaidimą. |
| Tik ~600 žaidimų, o ne visi | Atnaujinkite iki 0.5.4+ (naujos Steam appinfo dalys). Visiškam tikslumui pridėkite API raktą. |
| Žaidimo laikas atrodo per didelis | Tik rodymo klaida – pataisyta 0.7.9. Pačios Steam skaičius teisingas. |
| Nemokami paketai: „rate limited“ | Steam riba (≈30 per 90 min.). Programa palaukia pati. |
| Nemokami paketai: HTTP 403 | Paketas jūsų paskyrai ar regionui užblokuotas; jis praleidžiamas. Jei nepavyksta *visi*: prisijunkite iš naujo. |
| Prisijungimo langas iškart užsidaro | Edge ar Chrome naujinimas; bandykite dar kartą arba kita naršykle. |
| Langas sustingsta ties *Ieškoti naujinimų* (Python, 1.2.5–1.4.3) | Pataisyta 1.4.4. Vieną kartą įdiekite 1.4.4 su Windows Setup iš leidimo puslapio (ne per naujinimo langą). |
| Steam profilio patikra vėl ir vėl pradeda nuo mano bibliotekos | Pataisyta 1.4.6: atsakymai galioja bent 7 dienas. *Temos ir nustatymai → Podėlis ir Steam katalogas* ③ rodo abi pakopas. |
| Eigos metu per didelis pasiekimų skaičius (Python, iki 2.1.7) | Pataisyta 2.1.8. Neteisingas skaičius buvo tik rodomas, nieko papildomai neatrakinta. |
| Podėlyje „Programų duomenys“ tik kelios dešimtys įrašų | Normalu: jis pildosi tik prireikus, imant nemokamus paketus, programoms, apie kurias Steam katalogas atsakyti negali. |
| Telefonas neprisijungia | Tas pats Wi-Fi? Užkarda leidžia? Valdymas įjungtas? Tinkamas adresas (ne 127.0.0.1)? Ne namuose: *Ne namuose: per Cloudflare (be VPN)* / Tailscale. |
| Naršyklė įspėja dėl sertifikato | Taip ir turi būti (pačių sukurtas sertifikatas). Vieną kartą tęskite. |
| Įspėja Defender / SmartScreen / antivirusinė („Trojan“, „Wacatac“) | Klaidingas pavojus: programa nepasirašyta ir supakuota su PyInstaller. Atsisiųskite tik iš oficialaus leidimų puslapio ir palyginkite ten rodomą SHA-256. Tada programoje „Windows Security“ pasirinkite *Leisti* ir praneškite [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: „app is damaged“ | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Žurnalai

Kortelė 📜 Žurnalas → *Atidaryti žurnalo failą*. Nustatykite lygį *Viskas* (`debug_log_level: all`), kad matytumėte kiekvieną žingsnį. Paslaptys paslepiamos savaime, todėl žurnalo ištraukas galite siųsti, žr. [Pagalba ir kontaktai](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/lt/SUPPORT.md).
