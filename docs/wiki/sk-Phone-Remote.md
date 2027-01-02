# Ovládanie z telefónu 📱

Ovládajte program na PC z telefónu – bez cloudu, bez účtu. Telefón hovorí priamo s vaším PC.

## Dve cesty

| | Stránka v prehliadači | Aplikácia v telefóne |
|---|---|---|
| Nainštalovať | nič – otvorte stránku, *Pridať na plochu* | `.apk` pre Android / `.ipa` pre iPhone z vydania |
| Viac PC | nie | áno |
| Oznámenia na pozadí | obmedzene | áno |

## Zapnutie (PC)

*Nastavenia → Ovládanie z telefónu* (2.8.9)

**1. Zapnúť**

Pozerajte a ovládajte tento program z telefónu. Tri kroky a je hotovo.

**2. Kde chcete telefón používať?**

- **Len doma:** Telefón a PC sú v rovnakej Wi-Fi. Nič ďalšie netreba nastavovať.
- **Doma aj na cestách:** Doma beží všetko ďalej cez vašu Wi-Fi. Na cestách k tomu pribudne vaša vlastná bezplatná schránka Cloudflare. Telefón spárujete len raz a medzi oboma prepína sám.

## Párovanie (telefón)

### Len doma

1. Telefón musí byť v rovnakej Wi-Fi ako toto PC.  
2. Otvorte aplikáciu v telefóne, ťuknite na „Pridať PC“ a naskenujte tento QR kód. Bez aplikácie: naskenujte ho fotoaparátom a odkaz otvorte v prehliadači.  
3. Ak sa Windows opýta na bránu firewall, kliknite na „Povoliť prístup“.  
Robí sa to len raz pre každý telefón.  

### Doma aj na cestách

1. Otvorte aplikáciu v telefóne. Nezáleží na tom, kde ste, stačia aj mobilné dáta a VPN nevadí.  
2. Ťuknite na „Pridať PC“ a naskenujte tento QR kód.  
Stačí raz pre každý telefón. Potom sa prepína samo: doma vaša Wi-Fi, na cestách vaša schránka.  
Kód nikomu inému neukazujte, lebo telefón pustí dnu.  

## Inštalácia aplikácie

- **Android:** stiahnite `SteamIdleAutomation-vX.Y.Z-Android.apk`, otvorte ho a raz povoľte *Inštalovať neznáme aplikácie*. Aktualizácie sa inštalujú cez starú verziu.
- **iPhone:** stiahnite `…-iOS-unsigned.ipa`, nainštalujte ho cez [Sideloadly](https://sideloadly.io/) a svoje bezplatné Apple ID. Apple takým aplikáciám dovolí bežať 7 dní; Sideloadly ich obnovuje, kým beží na PC.

## Čo môžete robiť

Prehľad s postupom a zostávajúcim časom; spustenie a zastavenie herného času, achievementov a bezplatných balíkov; zoznamy s hľadaním; spustenie jednotlivých hier; zmena počtu hier naraz; čítanie protokolu; oznámenia (cieľ dosiahnutý, balíky pridané, beh skončil). Achievementy sa spustia až po potvrdení v telefóne.

**Alarm pri odpojení:** ak je PC 30 minút nedostupný (15–240, nastavuje sa pre každý PC), telefón vás raz upozorní a znova, keď je späť.

## Bezpečnosť

- **Štandardne vypnuté.**
- Každá požiadavka potrebuje párovací kód; 10 nesprávnych kódov danú adresu na minútu zamkne. *Nový kód* odpojí každý telefón.
- **Šifrované (0.7.7):** HTTPS s certifikátom, ktorý si PC vytvorí sám. QR kód nesie jeho odtlačok, takže aplikácia prijme len *váš* PC (pevne určený certifikát) – nikto v tej istej Wi-Fi nemôže počúvať. Od verzie 0.8.2 certifikát vytvára osvedčená knižnica `cryptography`/OpenSSL.
- **Nový certifikát:** nikdy / pri každom štarte (predvolené) / každých X dní alebo týždňov. Spárované telefóny ho prevezmú samy.
- Prehliadač varuje raz pri každom certifikáte (PC ho vytvoril sám) – to je v poriadku.

## Zostane spárované (1.2.2)

- Párovací kód, párovacie heslo, kľúč Steam API, kľúč IsThereAnyDeal a kľúč AI sa ukladajú **šifrované** v `config.json` (Windows DPAPI – otvorí ich len váš účet Windows na tomto PC). Čitateľné hodnoty starších verzií sa zašifrujú pri prvom štarte. Po reštarte aplikácie alebo PC sa telefón jednoducho znova pripojí.
- Aplikácia v telefóne drží svoje párovania v bezpečnom úložisku telefónu (Keystore / Kľúčenka).
- **Nová IP adresa?** Aplikácia sa v domácej sieti opýta na svoj PC (podľa ID vytvoreného z párovacieho hesla) a novú adresu prevezme sama. iPhone: ručne nainštalované aplikácie nesmú toto hľadanie posielať – novú adresu raz napíšte.

## Jednorazové kódy (1.2.2)

- Aplikácia už neposiela pevný kód, ale **8-miestny jednorazový kód** (TOTP, RFC 6238, HMAC-SHA256), ktorý sa mení každých 30 sekúnd a vytvára sa z párovacieho hesla. Kód, ktorý niekto zachytí, je o pol minúty bezcenný.
- Nové párovanie dostane náhodné **128-znakové heslo**. *🔑 Heslo pre jednorazové kódy …* vytvorí nové alebo vezme vaše vlastné (16–128 viditeľných znakov). Jeho zmena odpojí každý telefón – QR kód naskenujte znova.
- Hodiny telefónu a PC sa môžu trochu líšiť; aplikácia to vyrovná sama. Stránka v prehliadači naďalej používa párovací kód.

## Nastavenia aplikácie (1.2.2)

Ikona ozubeného kolieska v aplikácii: **Úvodná obrazovka** – automaticky (priamo PC, ak sa ukazuje len jeden), vždy prehľad, naposledy otvorený PC alebo jeden pevný PC. **Ukázané PC** – skryte PC, ktoré nepoužívate; zostanú spárované.

## Aplikácia v telefóne: rovno na hlavný PC (2.2.4)

- **Prehľad sa dá vypnúť:** keď je vypnutý, aplikácia sa vždy otvorí s vaším hlavným PC a šípka vľavo hore zmizne. Vaše ostatné PC a „Pridať PC“ sú potom na karte Nastavenia. Nájdete to hore v nastaveniach aplikácie v časti *Úvodná obrazovka* a tam sa volí aj hlavný PC.
- **Cesta sa ukazuje:** pod názvom PC teraz vidíte, ako je telefón pripojený: domáca sieť, Tailscale alebo Cloudflare.

## Aplikácia v telefóne: ping a zoznam zmien (2.2.6)

- **Tlačidlo ping:** na prehľade pod kartami. Stlačte ho, počkajte a objavia sa milisekundy za celú cestu z telefónu do PC a späť, spolu s cestou, ktorou to išlo. Ťuknutie na kartu ukáže posledné merania, čo sa meria a možnosti.
- **Zoznam zmien v aplikácii:** ťuknite v nastaveniach na verziu aplikácie: každá verzia, najnovšia ako prvá, vo vašom jazyku, s hľadaním a značkami pre verziu v telefóne a na PC. Kópia zostáva v telefóne, takže sa dá čítať aj bez internetu.

## Aplikácia v telefóne: história pingu (2.3.3)

- **Každý ping sa uchová:** PC zapíše každé meranie do svojej databázy vyrovnávacej pamäte a telefón si odtiaľ načíta históriu, za deň, týždeň alebo všetko. Nový telefón alebo znova nainštalovaná aplikácia ukáže staré merania hneď. Na PC to môžete vypnúť alebo nastaviť, ako dlho sa pingy uchovávajú.
- **Dva smery:** z telefónu do PC meria telefón, z PC do telefónu PC. V oboch prípadoch ide o cestu tam a späť, lebo čas jedným smerom by potreboval dvoje hodín, ktoré sa zhodujú na milisekundu.

## Aplikácia v telefóne: protokol ako miniterminál (2.4.8)

- **Načítavanie ako v hackerskom filme:** otvorte *Protokol* a skutočný protokol PC preletí riadok po riadku. Každý stavový riadok je nameraný: cesta k PC, šifrovanie, ako rýchlo PC odpovedal a koľko riadkov je už tu, ako číslo aj v percentách.
- **Zostáva naživo:** nové riadky sa dole objavujú samy. Posuňte sa nahor a čítajte v pokoji, jedno ťuknutie vás vráti na najnovší riadok. Celý protokol sa dá skopírovať. Po reštarte programu PC ukáže aj posledné riadky spred neho.
- **Koniec „prázdneho“ omylom:** stránka písala „Protokol je prázdny“, aj keď sa ešte načítavala alebo PC neodpovedal. Teraz povie, čo sa deje a prečo. V iPhone pozadie opäť vypĺňa celú šírku.
- **Všetko sa dá nastaviť:** rýchlosť (alebo úplne bez šou), raz za návštevu alebo zakaždým, zelená, jantárová, biela alebo farba aplikácie, počet riadkov, veľkosť písma a zalamovanie riadkov.

### Protokol v telefóne je živý a taký dlhý, ako chcete (2.7.4)

- **V reálnom čase:** nový riadok je v telefóne v okamihu, keď ho PC zapíše, aj na cestách cez vašu schránku Cloudflare. Doteraz prichádzali každých pár sekúnd celé balíky riadkov.
- **Koľko riadkov chcete:** zvoľte 100, 200, 500, 1000, 2000, 5000 alebo všetko v súbore protokolu, hneď hore na stránke protokolu. Všetko preletí a aj obrovský súbor je na obrazovke rýchlo.
- **Celý súbor protokolu:** telefón teraz ukazuje, čo PC zapisuje do súboru protokolu, nielen riadky v okne programu. Môžete prepnúť späť a zvoliť naživo, každé 3, 5 alebo 15 sekúnd, alebo len ručne.
- **Čo to potrebuje:** PC aj aplikáciu v telefóne od tejto verzie. Pri staršom PC sa stránka pozerá na nové riadky každé 3 sekundy.

### Protokol sa pri načítavaní už neprerušuje (2.8.3)

- **Naozaj príde všetko:** pri „Všetko“ sa protokol vedel po niekoľkých tisíckach riadkov zastaviť, lebo jediná stratená odpoveď ukončila celé načítavanie. Cez mobilné dáta, VPN alebo vašu schránku Cloudflare sa to stane ľahko. Teraz sa aplikácia sama opýta znova a pokračuje presne na tom istom riadku, nič nechýba a nič nie je dvakrát.
- **Prispôsobí sa spojeniu:** kúsky pri rýchlom spojení rastú a pri zlom sa zmenšujú. Ak je spojenie preč dlhšie, všetko doteraz načítané zostane a protokol pokračuje sám, hneď ako je späť, alebo cez „Načítavať ďalej“. Nová kvôli tomu musí byť len aplikácia v telefóne.

## Povedzte svojmu PC, čo má robiť: hlasové príkazy v aplikácii v telefóne (3.1.1)

- **Povedzte to alebo napíšte:** tlačidlo s mikrofónom na prehľade otvorí stránku. Funguje „Spusti Portal 2“, „Zastav všetko“ aj „12 hier naraz“ a PC nájde hru, aj keď názov rozumel len napoly.
- **Najprv ukázať, potom vykonať:** uvidíte, čo bolo počuť a čo by PC urobil, a vykoná sa to až po vašom ťuknutí. Ak chcete, vykoná sa to po 3 sekundách, alebo sa opýta, len keď si nie je istý. Odomykanie achievementov vždy potrebuje vlastné ťuknutie.
- **Žiadna nová služba, žiadne náklady:** počúva rozpoznávanie reči v telefóne a vete rozumie váš PC, v 37 jazykoch. Aplikácia pre Android nemá prístup k mikrofónu; iPhone sa opýta raz.
- **iPhone: aj so Siri a Skratkami:** „Príkaz pre GAMING-PC“ sa opýta na vetu, zopakuje, čo pochopil, a potom to urobí.

## Aplikácia pre Android: postavená úplne nanovo vo vzhľade Pixel (2.5.0)

- **Stavebné kamene samotného Googlu:** aplikácia pre Android teraz používa najnovší vzhľad Googlu, Material 3 Expressive: farby vašej tapety, veľké čísla, pohyblivé vlny postupu a skutočné obaly hier. Vyzerá a hýbe sa ako aplikácie v telefóne Pixel.
- **Všetko je znova tu:** presunula sa každá stránka, správa aj nastavenie a k tomu pribudli hodiny spolu naživo s dvoma desatinnými miestami a dlaždica do rýchlych nastavení. Sťahovaný súbor sa zmenšil z 58 MB na menej než 4 MB.
- **Ešte raz spárovať:** nainštalujte ju cez starú aplikáciu a znova naskenujte QR kód vášho PC. Aplikácia vám to pripomenie. Na PC sa nič nemení. Android 17 sa navyše opýta, či sa aplikácia smie rozprávať so zariadeniami vo vašej domácej sieti.
- **Dve skutočné aplikácie:** obe aplikácie v telefóne sú teraz napísané v jazyku svojho telefónu, spoločný kód Flutter je preč. Zvláštny súbor pre iPhone so systémom iOS starším než 17 preto končí verziou v2.4.9.

## Ohliadnutie za rokom je teraz aj v telefóne (2.7.7)

- **Osobný spis vášho PC na listovanie:** obálka, dochádzková karta, zmeny, povinnosti, vyznamenania a pracovný posudok, s rovnakými číslami ako v aplikácii pre PC. Aj tu dopadne pečiatka a cítite ju.
- **So Steam Replay:** čísla samotného Steamu stoja vedľa čísel vášho PC. Steamu sa pýta PC, takže vaše prihlásenie zostáva na PC.
- **Kde to nájdete:** na stránke „Knižnica“ celý rok a okolo Nového roka hneď na prvej stránke aplikácie v telefóne. Pozrieť sa môžete aj na skoršie roky.
- **Platí tu vaša voľba z PC:** preberajú sa skryté mená, triezvy posudok aj stránka so Steam Replay. PC aj aplikácia v telefóne potrebujú túto verziu alebo novšiu.

## Informačná tabuľa po výpadku internetu (2.5.1)

- **Informačná tabuľa v telefóne:** keď aplikáciu v telefóne nabudúce otvoríte, raz cez ňu bude tabuľa: ako dlho bol PC preč, čo bežalo ďalej a čo dorazilo. Správa vám povie, keď je PC späť a ako porovnanie dopadlo.

### Odškrtnite výpadky internetu, pozrite si ich neskôr a majte prehľad o všetkých IP adresách (2.8.5)

- **Odškrtnuté znamená preč:** oznam o výpadku má tlačidlo „Označiť ako prečítané“. Potom zmizne z prehľadu, na PC aj v každom telefóne. Predtým zostával celý deň.
- **História výpadkov:** PC si zapíše, kedy bol internet preč, ako dlho a či potom všetko dorazilo na Steam. PC aj telefón to ukazujú v časti „Internet a IP adresy“, s počtom, celkovým časom a najdlhším z nich. Ako dlho sa to uchováva, či sa počítajú krátke výpadky a či sa to vôbec zapisuje, je na vás (*Nastavenia → Vyrovnávacia pamäť*).
- **Ktoré zariadenie má ktorú IP:** rovnaká stránka uvádza adresy PC aj vašich telefónov: domáca sieť, mobilná sieť, VPN a adresa, ktorú vidí internet, s jej krajinou. Ťuknutie ju skopíruje. Adresa na internete pochádza od Cloudflare; môžete to vypnúť.
- **Cloudflare zostáva Cloudflare:** aplikácia v telefóne niekedy písala „Domáca sieť“, hoci bola pripojená cez Cloudflare. „Zatiaľ neznámy“ považovala za „doma“. Teraz ukazuje cestu, ktorou naozaj prišla posledná odpoveď, a nič, kým žiadna nebola.

### Nástražný drôt: koľko chýba, prečo a ako to napraviť (2.8.6)

- **Koniec „niečo nie je v poriadku“:** nástražný drôt pomenuje každú postihnutú hru, s hodinami v aplikácii, hodinami na Steame, rozdielom medzi nimi a časom, odkedy Steam už nepočíta. Pod tým je pravdepodobná príčina, napríklad výpadok internetu s jeho časmi, na PC aj v telefóne.
- **Oprava jedným ťuknutím:** „Reštartovať hru“ hru ukončí, spustí znova a dobehne chýbajúci čas. S „Opravovať samo“ to aplikácia robí sama, najviac dvakrát na hru; potom povie, čo ešte pomáha. Oboje sa dá vypnúť a stránka ukazuje, čo sa opravilo a či Steam znova počíta.
- **Skorší poplach:** aktualizácia aplikácie už nespúšťa čakanie úplne odznova. Pri hre, ktorá sa už skončila, stačí na poplach 30 chýbajúcich minút namiesto troch hodín. Obe hranice sú v nastaveniach.

## Aplikácia pre Android sa aktualizuje sama (2.5.2)

- **Aktualizácie samy od seba (Android):** aplikácia hľadá novú verziu na GitHube, stiahne ju a nainštaluje. Raz jej dovoľte inštalovať aplikácie; od Androidu 12 sa potom už nepýta. Staršie telefóny ukážu otázku Androidu zakaždým. Tlačidlo, ktoré to urobí hneď, je hore v časti „Čo je nové“.
- **Ako chcete:** inštalovať samo, stiahnuť a opýtať sa, len povedať, alebo vypnuté. V časti „Rozšírené“: ako často sa pozerá, len cez Wi-Fi, kedy smie inštalovať, len pri nabíjaní.
- **Skontrolované pred inštaláciou:** aplikácia porovná kontrolný súčet súboru so súčtom na GitHube a jeho podpis s vlastným. Súbor, ktorý nesedí, sa zmaže.
- **iPhone:** Apple nedovolí, aby sa aplikácia nainštalovaná z počítača sama nahradila. Aplikácia povie, keď je nová verzia, a zavedie vás k súboru.

## Aplikácia pre Android: späť na staršiu verziu a nový názov (2.7.5)

- **Späť na staršiu verziu:** otvorte staršiu verziu v zozname zmien aplikácie pre Android a ťuknite na „Vrátiť sa na …“. Varovanie povie, čo sa môže pokaziť a o čo prídete. „Pokračovať“ zostane 10 sekúnd zamknuté. Aplikácia súbor z GitHubu pred použitím skontroluje.
- **Od v2.7.5 zostane všetko:** tieto verzie sa nahrádzajú oboma smermi, s vašimi spárovanými PC, nastaveniami aj správami. Aplikácia si vaše nastavenia najprv zapíše a po návrate doplní, čo stará verzia zahodila.
- **Staršie než v2.7.5:** Android to dovolí len po odinštalovaní a to zmaže spárované PC, nastavenia a správy v telefóne. Aplikácia uloží skontrolovaný súbor do priečinka „Stiahnuté“ a ukáže tri zostávajúce kroky. Na PC sa nič nemení.
- **Automatické aktualizácie potom:** aplikácia vám predvolene o nových verziách len povie, aby sama hneď nevyliezla späť nahor. Zvolíte to v časti *Nastavenia aplikácie → Aktualizácie aplikácie → Rozšírené*.
- **Nový názov:** aplikácia v telefóne sa teraz v Androide aj v iPhone volá *SIA: Remote Control*, pod ikonou skrátene *SIA Remote*. SIA znamená Steam Idle Automation. Vaše spárované PC zostanú. Cesta späť v iPhone neexistuje, lebo to Apple nedovoľuje.

## Android: widget na plochu (3.1.0)

- **Váš PC na domovskej obrazovke:** widget ukazuje postup, zostávajúci čas a bežiace hry s ich obalmi, ktoré sa plnia farbou, ako sa blížia k cieľu. Prispôsobí sa veľkosti, od úzkeho pásika po celý zoznam. Ťuknutie otvorí príslušnú stránku alebo hru, jedno tlačidlo sa opýta znova, druhé spúšťa alebo zastavuje. Achievementy vie widget len zastaviť, lebo aplikácia sa pred ich odomknutím pýta.
- **Každý widget s vlastnými nastaveniami:** ktorý PC, herný čas, achievementy, Bezplatné balíky alebo všetko na jeden pohľad, svetlý alebo tmavý, priehľadnosť, veľkosť textu, počet a poradie hier a oveľa viac. Pridáte ho v nastaveniach aplikácie alebo podržaním voľného miesta na domovskej obrazovke; od Androidu 12 ho zmeníte podržaním widgetu.
- **Šetrný k batérii, aj mimo domu:** pýta sa každých 30 minút (dá sa nastaviť, alebo len po ťuknutí), pri slabej batérii má pauzu a funguje aj cez vašu schránku Cloudflare. Kým je zapnutá aplikácia alebo „Hlásiť hneď“, jednoducho počúva s nimi. Ak PC nie je dostupný, zostanú posledné čísla s ich časom. V deme ukazuje len vymyslený PC.
- **Android: „Ukazovať obaly hier“ sa dá vypnúť:** potom ani aplikácia, ani widget nenačítavajú obrázky zo Steamu. Zásady ochrany súkromia tento prepínač sľubovali už dávno, doteraz ho však mala len aplikácia pre iPhone.

## iPhone: widget doháňa Android (3.1.3)

- **Veľká verzia, zostávajúci čas a tlačidlá:** widget je teraz aj vo veľkej veľkosti a na iPade v extra veľkej, so zoznamom bežiacich hier, ktorých obaly sa plnia farbou. Ukazuje zostávajúci čas. Jedno tlačidlo sa opýta znova, druhé spúšťa alebo zastavuje, oboje bez otvorenia aplikácie. Achievementy sa tam dajú len zastaviť, lebo aplikácia sa pred ich odomknutím pýta.
- **Každý widget s vlastnými nastaveniami:** podržte ho a zvoľte „Upraviť widget“. Ktorý PC, ktorá oblasť alebo všetko na jeden pohľad, svetlý alebo tmavý, farba, veľkosť textu, počet a poradie hier, ako často sa pýta a oveľa viac.
- **PC sa pýta sám:** každých 30 minút, ak nezvolíte inak, aj cez vašu schránku Cloudflare. V režime nízkej spotreby má pauzu. Ak PC nie je dostupný, zostanú posledné čísla s ich časom.
- **Prázdny widget povie prečo:** ťuknutie vedie na novú stránku v aplikácii s dôvodom, návodom a náhľadom. Súbor pre iPhone teraz uvádza zásuvku, ktorú aplikácia a widgety zdieľajú, aby ju AltStore a SideStore vedeli zriadiť. Pri Sideloadly a bezplatnom Apple ID zostane widget pravdepodobne aj tak prázdny.

## Nastavenia telefónov v novom poradí, od začiatku všade rovnaké (3.1.5)

- **Všetky nastavenia PC na jednom mieste:** úplne dole na stránke PC v aplikácii v telefóne je teraz položka „Všetky nastavenia PC“. Je v nej aj stránka vzhľadu PC a odtiaľ fungujú aj mnohé tlačidlá, napríklad nová kontrola alebo skúšobná správa. Čo ide len na PC, ako zadávanie kľúčov, prihlasovanie a mazanie, je tam vymenované, namiesto toho, aby jednoducho chýbalo.
- **Všade rovnaké nastavenia, od začiatku zapnuté:** hneď nad tým zvolíte, či a čo sa zdieľa. Váš PC a jeho telefóny sa teraz zladia samy. Telefón to raz povie a jedno ťuknutie to vráti späť aj s jeho vlastnými nastaveniami. Kto už predtým povedal nie, má pokoj.
- **Nový prepínač na PC:** „Zahrnúť do synchronizácie aj telefóny“ v nastaveniach ovládania z telefónu, od začiatku zapnutý. Telefóny, ktoré nesmú meniť nastavenia, sa vynechajú.
- **Stále sa nikdy nezdieľa:** vzhľad, farby a všetko tajné. Čím by sa telefón mohol sám vymknúť, to sa naďalej mení len na PC.

## Aplikácie pre Android a iPhone na rovnakej úrovni (3.1.4)

- **Android, bez otvorenia aplikácie:** postup naživo sa dá obmedziť na herný čas, achievementy alebo bezplatné balíky, jedným tlačidlom všetko zastaví a odpočítava do ďalšej hry, ktorá skončí. Podržaním ikony aplikácie sa ponúkne stav, herný čas, bezplatné balíky a zastavenie.
- **Android, v aplikácii:** hru spustíte a zastavíte priamo zo zoznamu, môžete zdieľať jej stránku v obchode, filtrovať jej achievementy a vidieť, kedy ste ich odomkli. Nové nastavenia: ako často sa čísla obnovujú, otázka pred zastavením, vibrovanie a skrytý náhľad v prepínači aplikácií (Android 13 a novší).
- **iPhone:** zoznamy sa na konci načítavajú ďalej samy. Ak iOS blokuje fotoaparát alebo hlásenia, aplikácia to teraz povie a zavedie vás na správne nastavenie, namiesto čierneho obrazu alebo ničoho.
- **Zladené:** tieto nastavenia teraz putujú medzi Androidom a iPhonom, aj to, ktoré hodiny počíta rebríček. Farby a vzhľad má každé zariadenie vlastné. Čo povoľuje len jeden systém, zostáva tam, napríklad samočinná aktualizácia v Androide.

## Tlačidlo Uložiť namiesto toho, aby sa všetko menilo hneď (3.1.6)

- **Tlačidlo Uložiť:** nastavenia, po ktorých sa bežiaci zoznam skladá nanovo (minúty na hru, cieľ, poradie, výnimky a ďalšie), teraz počkajú, kým stlačíte „Uložiť“. Uloženie zastaví všetky bežiace hry a spustí ich znova s novými nastaveniami. Čas, ktorý bežali, sa počíta.
- **Android a iPhone:** rovnaké nastavenia tam majú rovnaké tlačidlo. Viac zmien ide do PC naraz.

## Porovnať achievementy (3.2.6)

- **Aj v Androide a v iPhone:** „Porovnať achievementy“ na stránke štatistík v aplikácii a na stránke každej hry: rebríček, jeden priateľ a každý achievement hry s dátumom. Ktoré telefóny to smú vidieť (`remote_friend_achievements`), určíte na PC: ako pri hodinách všetky, tie s „Ovládaním“, len telefóny správcu alebo žiadny. Cestou je to šifrované a telefón si z toho nič neukladá.

## Celá aplikácia v telefóne v reálnom čase (3.7.1)

- **Čo sa deje na PC, je hneď v telefóne:** každá stránka, ktorá ukazuje niečo z vášho PC, ide sama s ním, až raz za sekundu. Platí to pre prehľad, zoznamy, štatistiky, sťahovania aj všetko ostatné. Doteraz sa každá stránka pýtala znova každých pár sekúnd.
- **Cestuje len to, čo sa zmenilo:** PC čaká, kým je niečo inak, a potom pošle len tú časť. Kým sa nič nedeje, neposiela sa takmer nič.
- **Zadarmo aj na cestách:** cez vašu schránku Cloudflare aplikácia teraz drží otvorenú jednu linku, kým sa na ňu pozeráte. Cloudflare na nej počíta dvadsať správ ako jednu žiadosť. Aj PC počíta: po mnohých hodinách v jeden deň posiela redšie, každých 5 a neskôr každých 30 sekúnd, aby bezplatný limit vydržal.
- **Nastavte schránku ešte raz:** otvorená linka potrebuje jej novú verziu. PC vám to povie, stačí pár kliknutí a žiadny telefón netreba párovať znova. Dovtedy sa aplikácia na cestách pýta každých pár sekúnd ako predtým.
- **Android aj iPhone:** vedia to obe aplikácie. V nastaveniach aplikácie ponúka „Aktualizácia v reálnom čase“ možnosti „Vždy“, „Len na priamej ceste“ a „Vypnuté“. Na skutočnom iPhone to ešte nebolo vyskúšané.

## Herný večer s priateľmi zo Steamu (3.6.7)

- **V Androide aj v iPhone:** rovnaké skupiny, filtre aj los, tiež v deme. Ktoré telefóny to smú vidieť (`remote_night`), určíte na PC: ako pri hodinách všetky, tie s „Ovládaním“, len telefóny správcu alebo žiadny. Mená putujú šifrovane a telefón si z toho nič neukladá.
- Mená vašich priateľov a to, ktoré hry majú, potom idú z tohto PC do telefónu, vždy šifrovaným spojením. Steam aj tak ukazuje oboje každému a telefón si z toho nič neukladá.

## Porovnajte svoj herný čas s priateľmi aj v telefóne (3.2.1)

- **Android a iPhone:** porovnanie s priateľmi na Steame sa teraz otvára zo stránky štatistík v aplikácii: vaše miesto, kto je tesne nad vami a pod vami, všetci v poradí a každá hra vedľa priateľa, ktorý ju hral najviac. Všetky hodiny alebo posledné dva týždne, s hľadaním.
- **Jeden priateľ:** ťuknite na meno a uvidíte vedľa seba každú hru, ktorú máte obaja, všetky alebo len tie, v ktorých má jeden z vás viac. „Prečítať znova“ sa cez PC opýta Steamu nanovo.
- **Mená zostávajú vo vašich rukách:** idú len do spárovaných telefónov a len cez šifrované spojenie a telefón si nič z toho neukladá. Ktoré telefóny ich smú vidieť, určíte na PC: všetky, tie s „Ovládaním“, len telefóny správcu alebo žiadny (`remote_friends`).

## Oba časy v telefóne: pre hry, ktoré máte teraz, aj so všetkými bezplatnými balíkmi (3.7.2)

- **Polčas, poctivo:** kým bežia bezplatné balíky, ukazuje stránka Herný čas v telefóne dva časy, každý so svojimi percentami, v Androide aj v iPhone: kým budú hotové hry, ktoré máte teraz, a kým bude hotové všetko, čo bezplatné balíky ešte prinesú. Pod tým je, koľko balíkov ešte príde a kedy má byť všetko hotové. Ukazuje to aj stránka v prehliadači.
- **Jeden odhad pre všetkých:** aplikácia pre PC, telefóny aj stránka v prehliadači teraz počítajú s rovnakými číslami. Doteraz telefóny nevedeli, že bezplatné balíky stále pridávajú hry ani že achievementy berú hernému času miesta.

## Prihlásenie do Steamu telefónom opäť funguje, s varovaním skôr, než vyprší (3.7.3)

- **Steam to chce vidieť na vlastné oči:** aplikácia Steam už neprijme prihlasovací odkaz, ktorý otvorí iná aplikácia, trvá na skenovaní. PC preto teraz ukáže QR kód veľký a pred všetkým ostatným a aplikácia v telefóne vedie k skeneru Steamu, v Androide aj v iPhone. Ak je aplikácia Steam v druhom zariadení, telefón vie kód ukázať sám.
- **Varovanie, skôr než zhasne svetlo:** ak sa prihlásenie už nevie obnoviť samo, napríklad po novej inštalácii Windows, PC aj telefón to povedia, kým ešte funguje, aj so zostávajúcimi hodinami. Doteraz sa jednoducho o deň neskôr zastavilo. Oboje sa dá vypnúť.

## Herný čas sa skladá z blokov, na vlastnej stránke (3.1.7)

- **Bloky namiesto dlhého zoznamu nastavení:** čo beží, ako dlho a v akom poradí, sa teraz nastavuje priamo na stránke herného času. Plán sa skladá z blokov, ktoré idú jeden po druhom, napríklad: najprv platené hry do 36 až 384 hodín, potom každá bezplatná hra do 10 hodín. Plánov môžete mať viac a prepínať medzi nimi.
- **Android a iPhone:** rovnaké bloky sa otvárajú zo stránky herného času v aplikácii.

## Strážca kariet (3.3.1)

- **Aj v Androide a v iPhone:** stránka zberateľských kariet povie, kedy sa PC pozrelo naposledy, kedy sa pozrie znova a prečo čaká. Sú tam aj všetky nastavenia.

## Strážte a zálohujte svoje mody z Workshopu (3.5.9)

- **V Androide aj v iPhone:** rovnaký zoznam s hľadaním a filtrami, aj v deme. Odtiaľ môžete spustiť nový pohľad alebo kópiu; súbory vždy zostávajú na PC a priečinky sa nikdy neposielajú.
- Telefóny vidia mody s ich stavom a veľkosťou, nikdy priečinok tohto PC. Kópie vždy končia na PC. Skryté hry zostávajú skryté.

## Programy, ktoré sa spúšťajú a končia s vašimi hrami (3.5.8)

- **V Androide aj v iPhone:** vidíte, ktoré programy sú otvorené a čo sa stalo naposledy, aj v deme, a každý môžete zapnúť alebo vypnúť. Telefón nevie program pridať ani spustiť a nikdy nevidí súbor ani priečinok.
- Telefón vidí názvy programov, či sú otvorené a čo sa stalo naposledy, nikdy nie súbor ani priečinok. Telefóny, ktoré smú ovládať, môžu program zapnúť alebo vypnúť. Nemôžu ho pridať ani spustiť.

## Vaše hry z iných obchodov v porovnaní so Steamom (3.5.6)

- **V Androide aj v iPhone:** rovnaký zoznam s hľadaním a filtrami, aj v deme. Priečinky sa nikdy neposielajú, skryté hry zostávajú mimo a vy určíte, ktoré telefóny to smú vidieť.
- Telefón dostane názvy, obchody, či je hra nainštalovaná, vaše hodiny a zhodu so Steamom. Nikdy nedostane priečinok. Skryté hry zostávajú mimo.

## Vlastné poznámky, hodnotenia a stavy pre každú hru (3.5.5)

- **V Androide aj v iPhone:** čítať, písať, hodnotiť a pripínať z gauča, aj v deme. Ak sa poznámka medzitým zmenila na PC, nič sa neprepíše; dozviete sa to. Telefón si neukladá žiadnu kópiu a vy určíte, ktoré telefóny smú poznámky vidieť.
- Telefón dostane všetko, čo ste napísali, vaše hodnotenia, stavy aj hodiny, vždy zašifrované. Nič z toho si nenecháva. Telefóny, ktoré smú ovládať, môžu aj písať. Skryté hry zostávajú mimo.

## Pozrite si uložené hry vo svojom Steam Cloude a skopírujte ich do PC (3.5.3)

- **V Androide aj v iPhone:** rovnaký zoznam s hľadaním a filtrom, aj v deme, a tlačidlo, ktorým PC skopíruje jednu hru alebo všetky. Kópie vždy pristanú na PC a telefón nevidí názvy súborov.
- Telefóny vidia hry s počtom a veľkosťou súborov, nikdy nie názvy súborov ani obsah. Kópie idú vždy na PC. Skryté hry zostávajú mimo.

## Koľko ľudí práve hrá vaše hry (3.5.2)

- **V Androide aj v iPhone:** rovnaký zoznam s hľadaním a filtrom, aj v deme. Skryté hry zostávajú mimo.
- Telefón dostane názvy vašich hier, koľko ľudí ich hrá a vaše vlastné hodiny. Skryté hry zostávajú mimo.

## Pozrite si, zmeňte a vráťte možnosti spustenia všetkých svojich hier (3.5.0)

- **V Androide aj v iPhone len na čítanie:** možnosť spustenia vie spustiť ktorýkoľvek program, preto ju žiadny telefón nemôže zmeniť. Heslá a kľúče v nich sa začiernia, skôr než ich PC odošle.
- Len na čítanie: možnosti spustenia môžu spustiť akýkoľvek program, preto sa menia iba na PC. Heslá a kľúče v nich sú začiernené, skryté hry zostávajú mimo.

## Pozrite sa, ktoré DLC vašim hrám chýbajú a koľko stoja (3.4.9)

- **Aj v Androide a v iPhone:** stránka „DLC vašich hier“ v knižnici ukazuje rovnaké zoznamy. Telefón si z toho nič neukladá.
- Telefón dostane názvy a ceny chýbajúcich DLC a počet DLC, ktoré z každej hry máte. Skryté hry zostávajú mimo.

## Pozrite sa, ktoré z vašich hier sa už nedajú kúpiť (3.4.7)

- **Aj v Androide a v iPhone:** stránka „Už sa nepredávajú“ v knižnici ukazuje rovnaký zoznam. Telefón si z neho nič neukladá.
- Telefón dostane názvy týchto hier, odkedy sú preč a vaše hodiny v nich, na želanie aj tie z vášho zoznamu želaní. Skryté hry zostávajú mimo.

## Sťahovania Steamu na jeden pohľad (3.4.6)

- **Aj v Androide a v iPhone:** stránka „Sťahovanie v Steame“ v knižnici ukazuje to isté. Telefón, ktorý smie ovládať, vie nechať idlovanie uvoľniť miesto alebo pokračovať. Telefón si z toho nič neukladá.
- Telefón dostane názvy a veľkosti toho, čo Steam sťahuje a stiahol, rýchlosť a to, či idlovanie uvoľňuje miesto. Žiadne priečinky. Telefón, ktorý smie ovládať, môže nechať idlovanie uvoľniť miesto alebo pokračovať.

## Odpracujte svoju hromadu hanby (3.4.4)

- **Aj v Androide a v iPhone:** stránka „Hromada hanby“ v knižnici ukazuje rovnaké zoznamy. Telefón, ktorý smie ovládať, vie nastaviť aj stav hry. Telefón si z toho nič neukladá.
- Telefón dostane názvy vašich hier s ich stavom, vaše vlastné hodiny, čas prejdenia a kedy ste naposledy naozaj hrali. Stav hry môže aj nastaviť.

## Vitrína trofejí s vašimi najvzácnejšími achievementmi (3.4.3)

- **Aj v Androide a v iPhone:** stránka „Vitrína trofejí“ v knižnici ukazuje rovnaké zoznamy aj prepínač. Telefón si z toho nič neukladá.
- Telefón dostane názvy vašich najvzácnejších achievementov s ich hrami, body a súčty. Skryté hry zostávajú mimo.

## Denník toho, čo ste naozaj hrali (3.4.1)

- **Aj v Androide a v iPhone:** stránka „Herný denník“ v knižnici ukazuje rovnaké zoznamy. Telefón si z toho nič nenecháva a nič nemôže zmazať.
- Telefón dostane, kedy ste ktorú hru hrali a ako dlho, a skutočné hodiny vašej knižnice. Z telefónu sa nedá nič zmeniť ani zmazať.

## Ktoré hry môžu ísť preč, keď je disk plný (3.4.0)

- **Aj v Androide a v iPhone:** stránka „Uvoľniť miesto“ v knižnici ukazuje každý disk a rovnaký zoznam. Telefóny, ktoré smú PC ovládať, vedia hru ochrániť. Z telefónu sa nedá nič odinštalovať.
- Telefón dostane krátky názov každého disku, jeho voľné miesto a pri každej hre názov, veľkosť, vlastné hodiny, posledné hranie a vek zálohy uložených hier. Žiadne priečinky. Z telefónu sa nedá nič odinštalovať.

## Snímky obrazovky sa samy kopírujú do vášho priečinka (3.3.8)

- **Aj v Androide a v iPhone:** stránka „Snímky obrazovky“ v knižnici ukazuje, koľko obrázkov má každá hra a koľko z nich má kópiu. Telefóny, ktoré smú PC ovládať, vedia nechať skopírovať nové. Malé náhľady v telefóne sú vypnuté, kým ich nepovolíte na PC, lebo na snímkach môžu byť čety alebo mená.
- Do tých telefónov idú len názvy hier, počty, dátumy a veľkosti. Telefón, ktorý smie ovládať, môže dať skopírovať aj nové obrázky.
- Vypnuté, kým to nezapnete, lebo snímky môžu ukazovať chaty alebo mená. Posiela sa len malý náhľad zo Steamu, široký asi 200 pixelov, šifrovaným spojením a len keď v aplikácii otvoríte hru. Telefón si ho neukladá.

## Kontrola Steamu si všimne, keď Steam niečo zmení (3.3.7)

- **Aj v Androide a v iPhone:** stránka „Kontrola Steamu“ v knižnici ukazuje každý riadok, najprv to, na čo sa treba pozrieť. Telefóny, ktoré smú PC ovládať, vedia kontrolu spustiť. Na PC určíte, ktoré telefóny ju vidia.
- Stránka ukazuje len to, ktoré odpovede sú podľa očakávania, nikdy nie to, čo v nich je.

## Vaša úroveň Steam a najlacnejšia cesta nahor (3.3.5)

- **Aj v Androide a v iPhone:** stránka „Úroveň Steam“ v knižnici ukazuje úroveň, cieľ aj zoznam. Telefóny, ktoré smú PC ovládať, ho vedia nechať znova sa opýtať Steamu a hľadať lacnejšie sady. Na PC určíte, ktoré telefóny to vidia.
- Do tých telefónov ide vaša úroveň, vaše XP a odznaky najlacnejšej cesty. Telefón, ktorý smie ovládať, môže dať PC aj znova opýtať Steamu.

## Uložené hry sa zálohujú samy (3.3.4)

- **Aj v Androide a v iPhone:** stránka „Uložené hry“ v knižnici ukazuje, ktoré hry majú zálohy, z kedy a aké veľké. Telefóny, ktoré smú PC ovládať, tam vedia zálohu spustiť. Do telefónu nikdy nejde žiadny súbor a zálohy sa vracajú len na PC.
- Do tých telefónov idú len názvy hier a dátum a veľkosť záloh, nikdy súbor. Telefón, ktorý smie ovládať, môže zálohu aj spustiť.

## Želané ceny pre váš zoznam želaní (3.3.3)

- **Aj v Androide a v iPhone:** stránka „Zoznam želaní a alarm zliav“ v knižnici ukazuje ceny, najnižšie ceny a kedy ponuka končí, s hľadaním a filtrami. Telefóny, ktoré smú PC ovládať, tam vedia nastaviť želané ceny. Na PC určíte, ktoré telefóny zoznam vidia, a telefón si nič nenecháva.
- Zoznam, jeho ceny a vaše želania potom idú z tohto PC do tých telefónov, len šifrovaným spojením. Zmeniť želanie smie len telefón, ktorý smie ovládať.

## Kúpiť chýbajúce karty (3.2.7)

- **Aj v Androide a v iPhone:** „Kúpiť chýbajúce karty“ v štatistikách a na stránke zberateľských kariet. Počíta PC, telefón otvorí stránku Steamu vo svojom prehliadači, kde musíte byť prihlásení.
- Na Steame skontrolujte ceny a stlačte tam tlačidlo. Steam zadá nákupné objednávky a potrebuje dosť peňazí v Peňaženke Steam. Kúpené karty sa týždeň nedajú predať ani vymeniť. Ešte otvorené nákupné objednávky sa tu nepočítajú.
- **Všetky, nielen prvých desať:** PC teraz postupne číta ceny všetkých vyhovujúcich sád, či je telefón otvorený, alebo nie. Pýta sa dosť pomaly pre Steam, takže dlhý zoznam trvá niekoľko hodín, a po reštarte pokračuje tam, kde prestal. (3.9.8)
- **Stará cena zostáva viditeľná, aj s dátumom:** predtým po šiestich hodinách zmizla a vrátila sa ako „cena neznáma“. Košík sa ani teraz nikdy neplní starými cenami; PC sa najprv znova opýta Steamu. (3.9.8)
- **Vidíte, ako ďaleko to je:** PC aj telefón ukazujú napríklad „120 z 507“ a povedia, prečo cena ešte chýba. (3.9.8)
- **Dokončite, čo ste začali:** zoznam teraz ukazuje len to, čo ešte chýba do ďalšieho odznaku každej sady, takže z 22 kariet na sadu je hŕstka. Počet po zvolenú úroveň odznaku je vzdialený jedno ťuknutie. (4.0.1)
- **Zoraďte si to po svojom:** najmenej chýbajúcich kariet, najlacnejšie, najviac hrané alebo podľa názvu, teraz aj v telefóne. (4.0.1)
- **Čo to prinesie:** stránka povie, koľko odznakov a približne koľko peňazí treba na ďalšiu úroveň Steamu a koľko XP dajú všetky otvorené sady spolu. Kompletné sady a karty, ktoré ešte padajú zadarmo, sa rátajú zvlášť. (4.0.1)

## Neviditeľnosť pre priateľov (3.2.9)

- **Aj v Androide a v iPhone:** stránky herného času a achievementov ukazujú, či ste skrytí, a „Ukázať ma teraz“ alebo „Znova ma skryť“ to pre tento beh zmení. V telefóne sú aj všetky nastavenia.
- Kým sa hry idlujú, Steam vás priateľom ukazuje ako offline. Potom sa vráti váš starý stav. Na profile sa nič nemení: hodiny a nedávno hrané hry tam zostávajú viditeľné tak, ako to dovoľujú vaše nastavenia súkromia.

## Zaplatené ceny (3.3.0)

- **Aj v Androide a v iPhone:** stránka „Zaplatené ceny“ v knižnici ukazuje súčty, nákupy a lehoty, s hľadaním a filtrami. Vidia ju len telefóny správcu, ak na PC nezvolíte inak, a telefón si nič nenecháva.
- Čo ste kúpili a koľko to stálo, potom ide z tohto PC do tých telefónov, len šifrovaným spojením. Platobné údaje sa nečítajú ani neposielajú.

## Predaj celého inventára vlastným tempom (3.2.5)

- **Android a iPhone:** kým PC predáva, úvodná stránka ukazuje to isté s pauzou, zastavením a rýchlosťou. Telefón nikdy predaj nezačne ani nepotvrdí.
- **Aby Steam Guard stíhal:** ak chcete, urobte po určitom počte predmetov dlhšiu prestávku, počkajte, kým je priveľa ponúk nepotvrdených, a zvoľte poradie (ako v zozname, najprv najdrahšie alebo najlacnejšie, hra po hre). Potvrdzovanie zostáva na vás, v aplikácii Steam.

## Skryte jednotlivé hry v každom zozname (3.2.2)

- **Android a iPhone:** ťuknite na hru, potom na „Skryť hru“. Stránka *Zoznamy* ukazuje, koľko ich je skrytých, a vráti jednu alebo všetky.
- **Beží ďalej:** skrytá hra ďalej idluje a počíta sa do súčtov. To je rozdiel oproti zoznamu výnimiek, ktorý hru zastaví, ale ďalej ju ukazuje.

## Aplikácia pre Android: vyskúšajte ju bez PC (2.9.0)

- **Demo:** *Vyskúšať demo* na prázdnej úvodnej stránke (alebo dole v nastaveniach aplikácie) otvorí vymyslený PC s vymyslenými hrami. Každá stránka sa dá otvoriť a používať, nič sa neodosiela. Aplikácia pre iPhone to má už dlhšie.
- **Čo aplikácia robí, na jednom mieste:** dole v nastaveniach aplikácie teraz nájdete, na čo aplikácia je, čo o tom hovoria pravidlá Steamu, zásady ochrany súkromia a zdrojový kód.
- **Pripravené pre Google Play:** každé vydanie teraz obsahuje aj súbor pre obchod (`Google-Play.aab`). Aplikácia v ňom nemá vlastnú aktualizáciu, lebo tam ju robí Google Play. Aplikácia z GitHubu sa aktualizuje sama ako doteraz.
- **V deme vidíte len demo:** kým je otvorené, hlásenia, trvalá správa, dlaždica aj widgety sa týkajú len vymysleného PC. Váš skutočný PC idluje ďalej, ale telefón o ňom nehlási. Keď demo opustíte, samo sa to vráti a čas v deme sa nepočíta ako výpadok. Ak necháte demo otvorené a telefón odložíte, váš PC sa asi po hodine hlási znova. (2.9.9)
- **Android: „Postup naživo“ zmizne hneď:** postup v stavovom riadku zostával po vypnutí až štyri minúty, lebo telefón ešte čakal na odpoveď PC. Teraz zmizne okamžite a zostane preč, aj po vypnutí a zapnutí hlásení. Malá tichá správa patrí k „Hlásiť hneď“; Android ju vyžaduje, kým je spojenie otvorené. (2.9.9)

## Správa telefónov: každý telefón s vlastným kľúčom a právami (2.5.7)

- **Každý telefón zvlášť:** *Nastavenia → Ovládanie z telefónu* uvádza všetky spárované telefóny s názvom, zariadením, kedy boli naposledy videné a akou cestou. Každý sa dá samostatne premenovať aj odhlásiť, ostatné zostanú spárované.
- **Práva:** Len pozerať, Ovládanie alebo Správca pre každý telefón. Ostatné smie spravovať len telefón správcu. PC kontroluje práva pri každej jednej požiadavke; aplikácia len skrýva, čo nie je dovolené.
- **Odhlásený znamená vonku, aj na cestách:** každý telefón má teraz vlastný kľúč k PC aj k schránke Cloudflare. Doteraz nový kód schránku pred starými telefónmi nezavrel. PC vás požiada, aby ste staršiu schránku raz zriadili znova; telefóny si nič nevšimnú.
- **Žiadne nové párovanie:** už spárované telefóny idú ďalej ako doteraz a s novou aplikáciou si svoj kľúč vyzdvihnú samy. Odhlásený telefón to vľúdne povie a ponúkne nové spárovanie.
- **Aj bez okna:** `steam-idle phones` robí to isté v príkazovom riadku a telefón správcu v aplikácii v telefóne.

## Nastavenia programu v telefóne (2.9.8)

- **Takmer každý prepínač, číslo a voľba programu na PC je teraz aj v telefóne:** v časti *Nastavenia → Nastavenia programu*, s rovnakými stránkami ako v okne. Čo zmeníte, platí na PC hneď, doma aj na cestách.
- **Nájsť namiesto posúvania:** jedno hľadanie prejde všetky stránky. Každé nastavenie ukazuje, čo robí a čo sa odporúča, a jedno ťuknutie odporúčanie vráti.
- **Kto smie, určujete vy:** telefóny s právom „Len pozerať“ sa len pozerajú. *Telefóny s právom „Ovládanie“ smú meniť nastavenia programu* sa dá vypnúť. Stránky o prístupe, prihláseniach a iných službách vždy potrebujú telefón správcu.
- **Stále len na PC:** tabuľky, prihlásenia, tlačidlá, vzhľad a pár vecí, ktorými by ste sa mohli vymknúť. Heslá a kľúče nikdy neputujú, telefón vidí len to, či je niektoré uložené. Ďalšie pribudne krok za krokom.

## Názov tohto zariadenia (2.7.3)

- **Koniec bezmenného „iPhonu“:** PC teraz sám ukazuje presný model, napríklad „iPhone 17 Pro“. Už spárované telefóny ho nahlásia, keď sa nabudúce spoja s PC, nikto nemusí párovať znova.
- **Názov z nastavení iPhonu:** Apple ho pred aplikáciami skrýva. Aplikácia Skratky ho prečítať smie a vie ho odovzdať: *Nastavenia → Názov tohto zariadenia* v aplikácii v telefóne ukazuje tie štyri kroky. S automatizáciou zostáva sám aktuálny.
- **Alebo vlastný názov:** na tom istom mieste ho môžete napísať alebo vždy ukazovať model. Názov zadaný na PC má prednosť.

### Telefóny s Androidom ukazujú svoj model (2.8.7)

- **„Galaxy S24 Ultra“ namiesto „SM-S928B“:** v zozname telefónov sa telefón s Androidom teraz sám objaví pod názvom modelu, pod ktorým sa predáva. Aplikácia si nesie viac než 12 000 telefónov a tabletov z verejného zoznamu zariadení Googlu, online sa nič nevyhľadáva.
- **Rozhodujete vy:** *Nastavenia aplikácie → Názov tohto zariadenia* ponúka model (odporúčané), názov z nastavení Androidu alebo vlastný. Názov zadaný na PC má prednosť.
- **Ak chcete, s výrobcom vpredu:** nový prepínač zmení „Pixel 8“ na „Google Pixel 8“ a „iPhone 17 Pro“ na „Apple iPhone 17 Pro“. Je v Androide aj v iPhone a na začiatku je vypnutý.
- **Žiadne nové párovanie:** už spárované telefóny to nahlásia, keď sa nabudúce spoja s PC. Odteraz nahlásia aj nový názov alebo novú verziu Androidu.
- **iPhone: prepínač výrobcu na očiach:** „Pred modelom ukazovať výrobcu“ je teraz priamo v časti *Nastavenia aplikácie*, nielen za „Názov tohto zariadenia“. Keď má váš telefón vlastný názov, prepínač povie, že momentálne nič nemení. Android to hovorí tiež. (2.9.3)

## Messenger medzi PC a telefónmi, šifrovaný od konca po koniec (2.5.8)

- **Píšte si:** nová stránka *Messenger* posiela správy z PC do telefónu a späť. Pri viacerých telefónoch sú tu rozhovory vo dvojici aj skupiny, aj z telefónu do telefónu. Doma cez Wi-Fi, na cestách cez vašu vlastnú schránku Cloudflare.
- **Šifrované od konca po koniec:** odosielajúce zariadenie každú správu zapečatí a otvoriť ju vedia len prijímajúce. Nevie ju čítať ani Cloudflare, ani – medzi dvoma telefónmi – PC uprostred. Staré kľúče sa pravidelne zahadzujú a odhlásený telefón nové správy nedostáva.
- **Prísne tajné:** zakryte správy, kým na ne niekto neťukne, nechajte ich po prečítaní zničiť, porovnajte 60-miestne bezpečnostné číslo alebo všetko zničte jedným tlačidlom.
- **Rozhodujete vy:** čo hlásenie prezradí, či ostatní vidia, že ste niečo prečítali, ako dlho správy zostávajú a ako často sa kľúče menia. V aplikácii „Čo je chránené“ povie, čo je v bezpečí a čo nie.

**Čo je chránené**

- Každá správa sa zapečatí na odosielajúcom zariadení a otvorí sa až na prijímajúcich (HPKE s X25519 a AES-256, podpísané Ed25519). Nevie ju prečítať Cloudflare, ani PC uprostred, keď si píšu dva telefóny.
- PC vidí, kto komu a kedy píše a približne koľko. Cloudflare vidí len to, že niečo prechádza.
- Kľúče na listy sa pravidelne vymieňajú a zahadzujú. Čo niekto zaznamená dnes, sa o pár týždňov už nedá otvoriť, ani s ukradnutým zariadením.
- Nechránené: odomknuté alebo napadnuté zariadenie, snímky obrazovky, niekto, kto vám pozerá cez plece. Kým neporovnáte bezpečnostné číslo, prvému kľúču sa verí na slovo. Budúce kvantové počítače by zaznamenané listy mohli otvoriť.
- S rovnakými nastaveniami na všetkých zariadeniach si zapojené zariadenia navzájom povedia svoje nastavenia, zapečatené ako každá správa. Nikto sa nezapojí bez súhlasu priamo na zariadení. Kto je zapojený, môže meniť nastavenia aj ostatným, napríklad kedy sa mažú staré správy.
- Tento messenger nepreveril žiadny odborník zvonku. Na skutočné odpaľovacie kódy, prosím, naďalej používajte červený telefón.

**Messenger: rovnaké nastavenia na všetkých zariadeniach (2.9.5)**

- **Jeden prepínač a všetky zariadenia sa zhodnú:** zapnite „Rovnaké nastavenia na všetkých zariadeniach“ v nastaveniach messengera. Zmeňte niečo na jednom zariadení, napríklad ako dlho správy zostávajú, a zmení sa to na PC aj v každom zúčastnenom telefóne, v rozhovoroch vo dvojici aj v skupinách.
- **Opýta sa raz a potom už nikdy:** každé ďalšie zariadenie ukáže otázku raz a nič sa tam nezmení, kým nepoviete áno. Potom to beží samo, aj na cestách. Zariadenie, ktoré bolo vypnuté, to dobehne, keď bude nabudúce online.
- **Aj skupiny:** skupinu môžete premenovať a meniť, kto v nej je, z každého zúčastneného zariadenia, nielen z toho, ktoré ju vytvorilo.
- **Čo sa zdieľa, určujete vy:** v časti „Čo toto zariadenie zdieľa s ostatnými“ si každé zariadenie môže nechať jednotlivé nastavenia pre seba alebo kedykoľvek znova odísť. Nastavenia putujú zapečatené ako každá správa. Túto verziu potrebujú všetky zariadenia.

**Rovnaké nastavenia na všetkých zariadeniach, nielen v messengeri (2.9.7)**

- **Jedna zmena a platí všade:** „Rovnaké nastavenia na všetkých zariadeniach“ majú teraz vlastnú stránku v nastaveniach PC aj telefónov. Okrem messengera zahŕňajú, na čo ste upozorňovaní, protokol, ping, zoznam zmien, aktualizácie, cestu k PC a ďalšie. PC sa pripája nastaveniami, ktoré má s telefónmi spoločné.
- **Čo zostáva pri každom zariadení:** vzhľad, farby, veľkosti textu, prihlásenia, kľúče a priečinky sa nikdy nezdieľajú. V časti „Zdieľané z ostatných nastavení“ môže každé zariadenie vynechať aj celé témy.
- **Už to máte zapnuté?** Potom sa každé zariadenie ešte raz opýta, či sa smú pripojiť aj ostatné nastavenia. Kým nepoviete áno, zdieľa sa len messenger. Túto verziu potrebujú všetky zariadenia.

## Aplikácia pre iPhone s Liquid Glass (1.4.2)

- Od verzie 1.4.2 je aplikácia pre iPhone natívna (SwiftUI). V **iOS 26** sa kreslí v dizajne *Liquid Glass* od Apple; v iOS 17–18 ako matné sklo. Nainštalujte `…-iOS-unsigned.ipa` cez Sideloadly ako doteraz – vaše spárované PC zostanú.
- **Nastavenia → Dizajn** určuje vzhľad (automaticky, Liquid Glass, matné sklo, plné karty), číre alebo bežné sklo, farbu zvýraznenia, pozadie (polárna žiara, prechod farieb, obrázok hry, jednofarebne), tmavé/svetlé a vibrovanie. **Rozšírené** rozbalí zaoblenie rohov, rozostupy, zlievanie, panel kariet a stavový riadok (iOS 26), obrázky, krúžok alebo pásik, interval obnovy, veľkosť protokolu, *Pred zastavením sa opýtať*. Odporúčané hodnoty sú označené.
- Ikona aplikácie sa riadi plochou: svetlá, tmavá, zafarbená a v iOS 26 číre alebo zafarbené sklo. iPhony staršie než iOS 17 môžu používať klasické zostavenie vo Flutteri (`…-iOS-Flutter-classic.ipa` v ZIP All-Files verzie v2.4.9, posledné).

## Aplikácia pre iPhone s každou podrobnosťou a novým vzhľadom (2.0.5)

- **Každá karta sa otvorí:** herný čas, achievementy, Bezplatné balíky, knižnica, hodiny spolu, nástražný drôt aj udalosti Steam majú teraz každý vlastnú stránku. Rovnako každá hra, s cenou, časom prejdenia, ProtonDB a jej achievementmi. Tajné zostanú zakryté, kým na ne neťuknete. Aplikácia pre Android má rovnaké stránky.
- **Nový vzhľad pre iOS 27:** obaly sa zdola plnia farbou, kým sa nedosiahne cieľ, veľké čísla na jeden pohľad povedia, čo sa deje, a karty aj tlačidlá sú Liquid Glass. Staršie iPhony od iOS 17 dostanú matné sklo.
- **Aj mimo aplikácie:** aktivita naživo na zamknutej obrazovke a v Dynamic Islande, widgety, prepínače v Ovládacom centre, Siri a Skratky a vibrovanie. Všetko sa dá v nastaveniach vypnúť alebo upraviť.
- **Úprimná poznámka:** pri inštalácii cez Sideloadly budú widgety pravdepodobne namiesto čísel ukazovať len upozornenie, lebo nepodpísanému súboru chýba povolenie Applu na spoločný priečinok. Tieto doplnky zatiaľ bežali len v simulátore Applu, nie na skutočnom iPhone.

## Aplikácia pre iPhone: názov, demo a AltStore (2.0.6)

- **Nový názov v iPhone:** aplikácia sa teraz volá *Idle Remote*. Nie je to oficiálny produkt spoločnosti Valve. Program pre PC a aplikácia pre Android si svoje názvy nechávajú a vaše spárované PC zostanú.
- **Vyskúšajte bez PC:** *Vyskúšať demo* na úvodnej obrazovke alebo v časti *O aplikácii* otvorí každú stránku s vymysleným PC a vymyslenými hrami. Pruh to povie, na Steam nejde nič a jedna sekunda sa počíta ako jedna minúta.
- **TestFlight a AltStore PAL sú pripravené, ale ešte nie otvorené.** Potrebujú platený účet Apple a kontrolu každej verzie spoločnosťou Apple. Dovtedy inštalujte cez Sideloadly ako doteraz. AltStore PAL je dostupný len v EÚ, Japonsku a Brazílii.

## Hlásenia – priamo z aplikácie v telefóne (2.3.7)

- **Android: okamžite, bez druhej aplikácie:** aplikácia v telefóne si drží vlastné spojenie s PC, doma priamo a na cestách cez vašu vlastnú schránku. Android kvôli tomu ukazuje malú tichú správu, ktorú môžete skryť. Čo sa hlási, zvolíte vy.
- **iPhone: pripravené, nie dokončené:** skutočné push hlásenia potrebujú platený vývojársky účet Apple a kľúč vo vašej vlastnej schránke Cloudflare. Dovtedy rozhoduje iOS, kedy sa aplikácia smie pozrieť, takže správa môže meškať.
- **Skúšobné tlačidlo:** na PC aj v aplikácii v telefóne. Aplikácia ntfy zostáva ako ďalšia cesta, ale už ju netreba.
- **Ak používate schránku:** zriaďte ju na PC raz znova, potom budú správy prichádzať okamžite aj na cestách. Telefóny zostanú spárované.

**Aplikácia v telefóne vám povie o nových verziách (4.0.2)**

- **Telefón sa ozve, keď vyjde nová verzia:** správa uvedie verziu a jedným riadkom povie, čo je nové, v jazyku aplikácie. Ťuknutím sa otvorí zoznam zmien.
- **Žiadna nová záplava:** prvá verzia sa ohlási hneď, všetko, čo príde do šiestich hodín, sa spojí do jednej správy. Dá sa aj raz denne alebo každá zvlášť, prípadne vôbec.
- **Android a iPhone:** dokážu to obe aplikácie. Bez push od Apple rozhoduje iOS, kedy sa iPhone smie pozrieť, takže tam môže správa prísť o celé hodiny neskôr. Aplikácia to hovorí vedľa prepínača.
- **Verziu nájde vaše PC:** program na PC ju odovzdá, hneď ako sú súbory hotové, aj keď sa práve sám aktualizoval. Jeho vlastné vyhľadávanie aktualizácií musí byť na to zapnuté.

**Upozornenia: jedna správa namiesto 29 a upratanejšie nastavenia (2.9.6)**

- **Jedna správa namiesto 29:** nové bezplatné balíky a dokončené hry sa zbierajú a prídu spolu, napríklad „Je tu 29 nových bezplatných balíkov 💸“, s prvými názvami pod tým. Započítavajú sa teraz aj balíky, ktoré program pridá sám, hneď ako sa objavia.
- **Najprv čo, potom kedy:** stránka hlásení v aplikácii sa teraz v tomto poradí pýta, o čom chcete počuť a kedy: hneď ako je pokoj, v pevnom intervale, raz denne alebo okamžite. „Kedy“ platí pre všetky telefóny tohto PC a dá sa zmeniť v telefóne aj na PC.
- **Pre priateľov spamu:** každý balík ako samostatná správa stále existuje, ako „Hneď, každá zvlášť (veľa správ)“. Len to už nie je predvolené.
- **ntfy sa presunulo dozadu:** doplnková aplikácia je zbalená a lepšie vysvetlená. V Androide ju nepotrebuje nikto, aplikácia v telefóne hlási sama. Pomáha len na iPhone, ak majú správy prichádzať okamžite.

## Push do telefónu (1.8.8)

Zastihne telefón, aj keď je aplikácia v telefóne zatvorená alebo nie ste doma. Správy ukazuje bezplatná aplikácia ntfy. Idú cez jej server, ktorý ich môže čítať a vidí internetovú adresu tohto PC.

1. Nainštalujte do telefónu bezplatnú aplikáciu ntfy (App Store alebo Google Play).
2. Ťuknite v nej na + a zadajte názov kanála uvedený nižšie.
3. Poslať skúšobnú správu.

- **Ako to funguje:** Apple nedovoľuje push pre aplikácie nainštalované cez Sideloadly, preto správy prijíma bezplatná aplikácia *ntfy* (iPhone aj Android). Zapnite to, raz zadajte súkromný kanál v ntfy a pošlite skúšku.
- **Poplach, keď PC zmĺkne:** ak PC zamrzne alebo príde o prúd či internet, telefón po 30 minútach zazvoní (dá sa nastaviť). Poplach leží pripravený na serveri a PC ho odsúva, kým žije.
- **Aj z telefónu:** aplikácie v telefóne majú novú časť, ktorá push zapne, ukáže a skopíruje kanál a pošle skúšku.
- **Rozhodujete vy:** predvolene vypnuté, lebo správy prechádzajú serverom ntfy. Čo sa hlási, tiché hodiny, zbieranie, dôležitosť, denný limit, vlastný server a ďalšie sa dajú nastaviť, v režime servera aj bez okna.
- ntfy.sh dovoľuje obmedzený počet správ na internetovú adresu a deň. Za VPN sa oň delíte s cudzími ľuďmi. S bezplatným účtom ntfy a jeho tokenom máte vlastný prídel.

## Ranný prehľad (1.9.6)

Každé ráno krátka správa: koľko hodín pribudlo od posledného prehľadu, nové bezplatné hry, achievementy a chyby. To, čo ide do telefónu cez cudzí server push, obsahuje len čísla, ak tam nepovolíte názvy hier.

- **Každé ráno v telefóne:** koľko hodín pribudlo od poslednej správy a pri ktorých hrách, nové bezplatné hry, achievementy, chyby a čo práve beží. Správa príde do aplikácie v telefóne a cez ntfy, ak sú push správy zapnuté.
- **Nič sa nepočíta dvakrát:** program si zapamätá obraz vašej knižnice a nasledujúce ráno ho porovná. Zastavenia, pauzy a aktualizácie medzitým nič nezmenia.
- **Z domu odchádza len málo:** čo prechádza serverom ntfy, obsahuje len čísla. Názvy hier tam idú, len ak si to sami zapnete.
- **Rozhodujete vy:** čas a dni, čo v nej je, koľko názvov, ako neskoro ešte smie prísť, keď bol PC vypnutý, žiadna správa, keď sa nič nestalo. Tlačidlo ukáže správu kedykoľvek.

## Prihlásenie do Steamu cez telefón (2.0.3)

Keď Bezplatné balíky potrebujú nové prihlásenie, spustí ho jedno ťuknutie v aplikácii v telefóne. PC ukáže QR kód, naskenujete ho oficiálnou aplikáciou Steam a potvrdíte ho tam. Týmto programom neprejde žiadne heslo. Treba šifrované ovládanie z telefónu.

- **Štart v telefóne, skenovanie pri PC:** keď prihlásenie do Steamu vypršalo, aplikácia v telefóne ukáže, ktorý PC sa pýta. Jedno ťuknutie a tento PC ukáže QR kód, vy ho naskenujete a potvrdíte v oficiálnej aplikácii Steam a bezplatné balíky pokračujú tam, kde prestali.
- **Vaše heslo zostáva Steamu:** týmto programom nikdy neprejde. Odkaz putuje len cez šifrované spojenie do vášho telefónu, nikdy cez ntfy a nikdy do protokolu. Schvaľujte, len keď ste práve sami ťukli.
- **Obnovuje sa samo:** PC si schválené prihlásenie uchováva zašifrované AES-256 a obnovuje ho bez prehliadača. Môžete to vypnúť a nastaviť aj správu do telefónu, čas čakania a názov, ktorý Steam ukáže.
- **Úprimná poznámka:** vyžiadanie odkazu od Steamu bolo vyskúšané naozaj. Všetko po schválení zatiaľ len so simulovaným Steamom.

## Steam Deck (1.9.2)

Plugin pre [Decky Loader](https://decky.xyz/) ukazuje stav idlovania v hernom režime. Deck sa len pozerá a dáva príkazy; samotné idlovanie prebieha naďalej na PC.

1. **Získajte Decky:** ak ešte Decky Loader nemáte, nainštalujte ho v režime pracovnej plochy.
2. **Stiahnite plugin:** stále v režime pracovnej plochy stiahnite z vydania `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip`. Nerozbaľujte ho.
3. **Nainštalujte:** späť v hernom režime stlačte tlačidlo **…** → Decky (ikona zástrčky) → ozubené koliesko. V časti *General* zapnite *Developer mode* a potom zvoľte *Developer → Install Plugin from ZIP File → Browse*.
4. **Spárujte:** na PC zapnite ovládanie z telefónu. V plugine zvoľte *Prehľadať domácu sieť* alebo napíšte adresu, porovnajte odtlačok s tým na PC a napíšte 8-znakový kód.

- **Ukazuje:** herný čas, achievementy a bezplatné balíky s postupom a zostávajúcim časom, práve bežiace hry a prečo je niečo pozastavené. Bodka na ikone to ukáže na prvý pohľad: zelená = beží, žltá = čaká, sivá = vypnuté, červená = PC je nedostupný.
- **Správy:** cieľ dosiahnutý, všetko hotové, balíky pridané, zastavené; viac v časti *Nastavenia*, ďalšie možnosti v časti *Rozšírené*.
- **Bezpečnosť:** rovnaké šifrovanie, kontrola certifikátu a jednorazové kódy ako v aplikácii v telefóne. Párovanie je na Decku uložené v súbore, ktorý môže čítať len používateľ Decku; samotný súbor šifrovaný nie je. *Nový kód* alebo nové heslo na PC stratený Deck vymkne.
- **Aktualizácie:** Decky pluginy zo súboru ZIP sám neaktualizuje. Nový ZIP nainštalujte rovnako; párovanie zostane.
- **Úprimná poznámka:** zatiaľ vyskúšané bez skutočného Steam Decku. Prekvapenia najskôr čakajú pri pohybe ovládačom, klávesnici na obrazovke a pohotovosti.

## Na cestách

### Ovládanie z telefónu na cestách (bez VPN) (2.1.6)

Dostaňte sa k tomuto PC odkiaľkoľvek. Telefón a PC sa stretnú v schránke vo vašom vlastnom bezplatnom účte Cloudflare. Cloudflare nosí len zapečatené listy: sú zašifrované a kľúč má len toto PC a vaše spárované telefóny.

1. Vytvorte si bezplatný účet Cloudflare (alebo použite ten, ktorý máte).
2. Otvoriť stránku tokenu. Všetko je už vyplnené: „Continue to summary“, potom „Create Token“, a skopírujte ho.
3. Vložte ho sem a nastavte. Program token použije raz a neuchováva ho.
4. Potom spárujte telefón QR kódom. Stačí raz, pre doma aj na cesty.

- **Dostupnosť vášho PC odkiaľkoľvek:** telefón a PC sa stretnú v malej schránke vo vašom vlastnom bezplatnom účte Cloudflare. Zriadite ju raz pár kliknutiami v Nastaveniach, v skupine Ovládanie z telefónu. Aplikácie v telefóne sa cestu naučia samy, keď ich nabudúce otvoríte doma, bez nového QR kódu. Doma sa s PC rozprávajú ďalej priamo.
- **Nikto nečíta s vami:** každá správa sa zapečatí šifrou AES-256, skôr než opustí PC alebo telefón. Cloudflare nosí len zatvorené obálky. Vo vašom smerovači sa neotvára žiadny port a vy určujete, či telefón na cestách smie ovládať, prihlasovať sa do Steamu a vidieť protokol, alebo len pozerať.
- **Vyskúšané na skutočnom iPhone:** cesta cez Cloudflare funguje cez mobilné dáta, dokonca aj keď má PC aj telefón každý vlastnú VPN (Proton VPN). VPN môže zostať zapnutá na oboch zariadeniach.
- **Jedna karta namiesto dvoch:** Wi-Fi doma a Cloudflare na cestách sú teraz spolu, s jednoduchšími vysvetleniami. Keď je schránka zriadená, kroky na jej zriadenie zmiznú.
- **Adresa zostáva:** adresa v QR kóde sa zapamätá. Iná sa použije, až keď ju potvrdíte. Už spárovaných telefónov sa to netýka.
- **Ktorou cestou to ide?** Karta ukazuje, či je váš telefón práve pripojený cez Wi-Fi, Tailscale alebo Cloudflare, alebo kedy tu bol naposledy. Vo všetkých troch oknách na PC.
- Zvyčajne to nechajte tak. Inú adresu treba len pre Tailscale alebo druhú sieť a program sa pred zmenou opýta. Cloudflare v tomto zozname nie je, lebo tú cestu si telefón nájde sám. (2.2.3)

### Spárovanie telefónu odkiaľkoľvek (2.7.2)

- **Domáca sieť nie je potrebná:** *Nastavenia → Ovládanie z telefónu → Doma aj na cestách* ukáže QR kód. Naskenujte ho aplikáciou v telefóne cez mobilné dáta, v inej Wi-Fi alebo so zapnutou VPN. Doteraz musel byť telefón raz v rovnakej Wi-Fi.
- **Pozvánka, nie univerzálny kľúč:** QR kód vpustí jeden telefón, na 10 minút, a nič iné nevie. Obe čísla sa dajú nastaviť. Spoločný párovací kód v ňom nie je. Telefón hneď dostane vlastný kľúč, takže mu môžete dať práva a odhlásiť ho ako každý iný.
- **VPN sa volá svojím menom:** keď PC neodpovedá a je zapnutá VPN, aplikácia v telefóne to teraz povie a poradí, čo pomáha, namiesto obyčajného „nedostupné“.
- **Čo to potrebuje:** schránku vo vašom vlastnom účte Cloudflare. PC vám povie, ak je vaša pristará a treba ju raz zriadiť znova.

### Telefón môže priviesť ďalší telefón (2.8.8)

- **Pri PC nemusí nikto sedieť:** telefón správcu ukáže QR kód v časti *Spravovať telefóny → Spárovať ďalší telefón*. Druhý telefón ho naskenuje, alebo ho pošlete ako odkaz. Funguje to odkiaľkoľvek, cez vašu vlastnú schránku Cloudflare.
- **Čo smie ten nový, určujete vy:** len pozerať alebo ovládať, ako dlho QR kód platí a koľko telefónov vpustí. Správcu z neho nikdy neurobí; to spravíte potom v zozname. Ak pozývajúci telefón stratí práva správcu, jeho QR kód hneď prestane platiť.
- **Čo to potrebuje:** túto verziu na PC aj v telefóne správcu a schránku. Nový telefón potrebuje verziu 2.7.2 alebo novšiu.

### Zoznam telefónov: aká stará je bezpečnostná aktualizácia Androidu? (2.9.4)

- **Skutočný vek telefónu s Androidom:** Pixely hovoria vždy len „Android 17“, aj po veľkých aktualizáciách. Zoznam spárovaných telefónov na PC teraz ukazuje aj dátum bezpečnostnej aktualizácie. Aplikácia v telefóne ho posiela len vášmu PC a znova po každej aktualizácii.
- **Zaostávajúce telefóny sú na očiach:** ak je aktualizácia staršia ako 90 dní, objaví sa pri nej ⚠. Počet dní môžete nastaviť („Označiť bezpečnostné aktualizácie staršie než toľkoto dní“) alebo dátum vypnúť („Ukazovať dátum bezpečnostnej aktualizácie pri telefónoch s Androidom“), oboje v časti *Ovládanie z telefónu → Rozšírené*. Túto verziu potrebuje aj aplikácia v telefóne.

### Druhá cesta: Tailscale (VPN)

Nainštalujte [Tailscale](https://tailscale.com/) na PC aj do telefónu a použite adresu označenú *Tailscale* (100.x.x.x). V smerovači neotvárajte žiadny port.

**Proton VPN a podobné tu nepomôžu:** vedú váš telefón do internetu, nie k vašim vlastným zariadeniam, a Android naraz pustí len jednu VPN. Tailscale (na súkromné použitie zadarmo) spája vaše vlastné zariadenia priamo a šifrovane.

Vývojári: API je opísané v [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Malá oslava, keď váš celkový herný čas dosiahne cieľ, na PC aj v telefóne (3.0.7)

- **20 000 hodín sa stane len raz:** keď váš celkový herný čas dosiahne cieľ, PC aj aplikácia v telefóne to povedia. Každý cieľ sa oslávi presne raz, aj po reštarte. Ak ste ho prekročili do 7 dní pred touto aktualizáciou, oslava sa dobehne.
- **Neprekáža:** malý lístok s tlačidlom „Ukázať obrázok“, nič viac. Počká, kým sami hráte, a v noci do rána.
- **Obrázok na zdieľanie:** vaše hodiny, dni bez prestávky, dátum a počet hier, na šírku, štvorec alebo na výšku. Na PC ho uložíte alebo skopírujete, v telefóne zdieľate. Dovtedy zostáva vo vašom zariadení. Všetky dosiahnuté ciele nájdete v časti *Dosiahnuté ciele*.
