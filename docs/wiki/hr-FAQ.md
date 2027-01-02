# Česta pitanja i rješavanje problema

## Pitanja

**Mogu li dobiti zabranu?**
Da, to se može dogoditi. Odjeljak 4 [ugovora za Steam pretplatnike](https://store.steampowered.com/subscriber_agreement/) zabranjuje automatizirane programe i kao primjer navodi lažirano vrijeme igranja. Valve zato može ograničiti ili zatvoriti račun, i bez upozorenja. I pojedine igre mogu imati vlastita pravila. Zato program koristi samo s **vlastitim** računom i **nikad s igrama koje imaju zaštitu protiv varanja**: ondje može dovesti do zabrane. Otključavanje postignuća je prema zadanim postavkama isključeno.

**Mora li igra biti instalirana?**
Ne. Korisna je samo *jedna* instalirana igra jer se posuđuje njezin `steam_api64.dll` – a od verzije 0.7.3 ni to više ne treba (Steamov vlastiti `steamclient64.dll`).

**Mogu li u međuvremenu normalno igrati?**
Da. Od verzije 0.7.2 idlanje pauzira dok igraš. Steam prijateljima igru koja se idla može prikazati kao igru koju igraš. Od verzije 1.5.2 i dok igraš na drugom uređaju, npr. na Steam Decku.

**Mogu li koristiti više Steam računa?**
Da, od verzije 1.5.9: *Postavke → Steam računi* prebacuje između računa koje Steam već pamti, bez lozinke. Istodobno je prijavljen samo jedan račun, pa idla samo jedan.

**Zašto 30 igara, a ne više?**
Steam dopušta 32 istodobno po računu. 30 ostavlja mjesta za tebe.

**Mora li računalo ostati uključeno?**
Da, vrijeme igranja broji se samo dok program radi. Zaustavi i nastavi kad god želiš – napredak je spremljen.

**Flutter program za računalo je završio**
Njegova je zadnja verzija v2.2.8 i ostaje dostupna na [vlastitoj stranici](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Instalirana kopija radi i dalje, ali više ne dobiva ažuriranja. Postavke i napredak su zajednički: instaliraj program iz ovog izdanja i nastavi. Telefonske aplikacije ostaju i dolaze sa svakim izdanjem.

**Kamo je program nestao kad se zatvorio?**
Ako je za X prozora odabrano da radi dalje kraj sata, idla i dalje i stoji kao mala ikona u području obavijesti dolje desno na programskoj traci (možda iza strelice ^). Klikni je za pregled, a u izborniku ponovno otvori prozor ili odaberi *Zatvori program*. Mijenja se pod *Postavke → Dodaci*.

**Našla se greška / sigurnosni problem.**
Greške: piši nam, vidi [Pomoć i kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/hr/SUPPORT.md). Sigurnosni problemi: prijavi ih privatno, vidi [sigurnosna pravila](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/hr/SECURITY.md).

**Mogu li o napretku pitati Claude, ChatGPT ili drugi AI?**
Da: *Postavke → AI pomoćnici (MCP)*, vidi [AI pomoćnici](hr-AI-Assistants).

**Koje jezike program govori?**
Python program govori 17: engleski, njemački, francuski, španjolski, talijanski, portugalski (Brazil), nizozemski, poljski, ruski, ukrajinski, turski, japanski, kineski (pojednostavljeni i tradicionalni), korejski, arapski i hindski (1.4.0). Uz *Postavke → Jezik: Auto / sustav* slijedi jezik prikaza Windowsa, a ako tog jezika nema, koristi engleski. Promjena vrijedi nakon ponovnog pokretanja. **Predomisli se kad god želiš:** pod „Postavke → Jezici → Upravljaj jezicima” jednim klikom preuzimaš dodatne jezike ili uklanjaš one koji ti ne trebaju, bez novog Setupa i bez administratora. Jezik koji je odabran, ali nedostaje, preuzima se sam; to se može isključiti. (3.6.0) **35 jezika umjesto 17:** program sada govori i Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Isto vrijedi za aplikacije za Android i iPhone i proširenje preglednika, a svaki jezik ima vlastiti README. (3.6.3) **Ubaci i tu je:** stavi jezičnu datoteku u `languages` ili font u `fonts` i možeš ih odabrati nakon sljedećeg pokretanja. Izbriši ih i nema ih više. Ništa drugo ne treba mijenjati. (3.6.5)

## Problemi

| Problem | Rješenje |
|---|---|
| Dvije aktivnosti uživo na iPhoneu, a jedna je zamrznuta | Otvori aplikaciju jednom i stara nestaje. (3.9.9) |
| Kupi kartice koje nedostaju: cijena nepoznata | Računalo sada malo-pomalo učitava cijene svih odgovarajućih skupova, bio telefon otvoren ili ne. Pita dovoljno polako za Steam, pa dugačak popis traje nekoliko sati, a nakon ponovnog pokretanja nastavlja gdje je stalo. (3.9.8) |
| Prozor se ne može pomaknuti nakon uključivanja monitora | Vraća se sam nakon otprilike tri sekunde. Ako se ne vrati: Esc, zatim Windows + strelica lijevo. (3.9.4) |
| Prozor prekriva cijeli zaslon | **Izađi iz cijelog zaslona** – natrag u prozor: ovaj gumb, F11, Esc, dvostruki klik na naslovnu traku ili povlačenje naslovne trake. (3.7.7) |
| Test na Steamu ništa ne pokazuje | Radi li Steam i je li prijavljen? Isti korisnik Windowsa? Pogledaj karticu 📜 Zapisnik. |
| „Steam init failed” (izlazni kod 3) | Steam ne radi ili ga ova igra odbija (neke igre). Preskače se. |
| „DLL problem” (izlazni kod 2) | Steamov `steamclient64.dll` nije pronađen → provjeri mapu Steama u postavkama ili `steam_library` prebaci na `game` i instaliraj bilo koju malu Steam igru. |
| Samo ~600 igara umjesto svih | Ažuriraj na 0.5.4+ (Steamovi novi dijelovi appinfo datoteke). Za punu točnost dodaj API ključ. |
| Vremena igranja izgledaju previsoka | Samo prikaz – ispravljeno u 0.7.9. Steamov vlastiti broj je točan. |
| Besplatni paketi: „rate limited” | Steamovo ograničenje (≈30 u 90 min). Program sam čeka. |
| Besplatni paketi: HTTP 403 | Paket je blokiran za tvoj račun/regiju; preskače se. Ako *svi* ne uspiju: prijavi se ponovno. |
| Prozor za prijavu odmah se zatvara | Ažuriranje Edgea/Chromea; pokušaj ponovno ili s drugim preglednikom. |
| Prozor se zamrzne pri *Traži ažuriranja* (Python, 1.2.5–1.4.3) | Ispravljeno u 1.4.4. Verziju 1.4.4 instaliraj jednom Windows Setupom sa stranice izdanja (ne putem prozora za ažuriranje). |
| Provjera Steam profila uvijek iznova počinje od moje biblioteke | Ispravljeno u 1.4.6: odgovori ostaju svježi najmanje 7 dana. Obje faze pokazuje blok ③ u postavkama međuspremnika i kataloga Steama. |
| Broj postignuća previsok tijekom prolaza (Python, do 2.1.7) | Ispravljeno u 2.1.8. Pogrešan se broj samo prikazivao, ništa dodatno nije otključano. |
| Međuspremnik pojedinosti o aplikacijama ima samo nekoliko desetaka unosa | Normalno: puni se samo po potrebi pri preuzimanju besplatnih paketa, za aplikacije za koje katalog Steama nema odgovor. |
| Telefon se ne može povezati | Isti Wi-Fi? Dopušta li vatrozid? Je li upravljač uključen? Prava adresa (ne 127.0.0.1)? U pokretu: put preko Cloudflarea (bez VPN-a) / Tailscale. |
| Preglednik upozorava na certifikat | Očekivano (certifikat je izrađen na tvojem računalu). Jednom nastavi. |
| Defender / SmartScreen / antivirusni program upozorava („Trojan”, „Wacatac”) | Lažna uzbuna: program nema potpis koda i zapakiran je PyInstallerom. Preuzimaj samo sa službene stranice izdanja i usporedi SHA-256 koji ondje piše. Zatim ga dopusti u Windows sigurnosti i prijavi na [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: „aplikacija je oštećena” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Zapisnici

Kartica 📜 Zapisnik → gumb za otvaranje datoteke zapisnika. Za svaki korak postavi razinu na *Sve* (`debug_log_level: all`). Tajne se automatski skrivaju, pa možeš poslati i dijelove zapisnika, vidi [Pomoć i kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/hr/SUPPORT.md).
