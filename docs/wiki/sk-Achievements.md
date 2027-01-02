# Achievementy 🏆

> Achievementy sú **štandardne vypnuté**. Ich odomykanie je vaše rozhodnutie – mnohí hráči to považujú za podvádzanie vo vlastnom profile a niektoré hry na to reagujú.

## Režimy

- **Len achievementy:** program prechádza hry s achievementmi a odomyká ich bez idlovania herného času (5-sekundová relácia na hru).
- **Achievementy jednotlivej hry** (0.6.7): pravým tlačidlom na hru › *Achievementy …* ukáže každý achievement s podielom odomknutí. Jednotlivé achievementy odomknite alebo **znova zamknite**.
- **Prirodzené odomykanie** (0.6.8): najprv najbežnejšie achievementy (podľa celosvetového podielu odomknutí) s náhodnou pauzou medzi nimi – vyzerá to ako skutočné hranie namiesto 50 trofejí za jednu sekundu.

## Nastavenia

| Nastavenie | Význam |
|---|---|
| Hry naraz (`achievements_max_parallel`) | oddelene od herného času, predvolene 1 |
| Najviac na hru (`achievements_max`) | `0` = všetky |
| Pauza medzi nimi (`achievements_delay_seconds`) | sekúnd medzi dvoma achievementmi |
| Náhodne až do (`achievements_delay_max_seconds`) | pri prirodzenom odomykaní: náhodná pauza medzi oboma hodnotami |
| Prirodzené poradie (`achievements_natural`) | najprv bežné |
| Poradie (`achievements_order`) | postup, najviac/najmenej achievementov, najviac otvorených, názov, náhodne |

## Tempo odomykania ako pri hraní (1.5.4)

Pre režim achievementov: poradie a pauzy sa riadia skutočným hraním namiesto pevného počtu sekúnd. Každá hra zostane celý svoj čas otvorená a drží si miesto. Určené pre achievementy hier pre jedného hráča na vlastnom účte; zoznam výnimiek (hry pre viac hráčov a s ochranou proti podvádzaniu) platí ďalej.

- **Poradie a prestávky podľa celosvetových podielov:** bežné achievementy idú ako prvé a čím vzácnejší je ďalší, tým dlhšia prestávka. Určíte hodiny na hru alebo priemerné minúty na achievement.
- **Alebo ako verejný profil priateľa:** rovnaké poradie a prestávky ako v časoch odomknutia toho priateľa, ak chcete, rýchlejšie. Achievementy, ktoré priateľ nemá, a hry, ktoré profil neukazuje, sa riadia celosvetovými podielmi alebo zostanú zamknuté, ako si zvolíte.
- **Predvolene vypnuté, každá hodnota sa dá nastaviť:** nová skupina nastavení *Tempo odomykania (ako pri hraní)* s náhodnou odchýlkou, najkratšou a najdlhšou prestávkou a náhľadom naživo (`ach_pace_*` v `config.json`). Zoznam výnimiek platí ďalej, zastavený beh pokračuje neskôr a Steam ako vždy ukazuje skutočný dátum odomknutia.

## Tempo odomykania podľa skutočných profilov (2.5.4)

- **Viac profilov:** ako šablóna môže slúžiť až päť verejných profilov. Aplikácia vezme prvý, ktorý sa hodí, alebo ten s najviac achievementmi. Preskočí profily, ktoré sú súkromné, majú primálo časov odomknutia alebo dostali väčšinu achievementov v tej istej chvíli.
- **Podľa vášho času:** prevezmite poradie aj prestávky, alebo len poradie, a celú šablónu natiahnite či skráťte na toľko hodín, koľko chcete. Achievementy, ktoré v profile chýbajú, môžu ísť medzi ne tam, kam sa hodí ich celosvetový podiel. Na požiadanie sa v noci nič neodomkne.
- **Náhľad pri každej hre:** „Šablóna tempa“ v achievementoch hry ukáže poradie, prestávku a očakávaný čas, skôr než sa niečo stane. Každá hra môže mať vlastný profil.
- **Uchováva sa málo:** len názvy achievementov a sekundy medzi nimi, žiadne meno, žiadne SteamID, žiadny dátum. Pozastavená hra pokračuje s tou istou šablónou, aj offline (30 dní, dá sa nastaviť, zmazať sa dá na stránke vyrovnávacej pamäte).

## Stratených 100 %: dokončené hry, ktoré dostali nové achievementy (3.2.0)

Vývojár pridá achievementy do hry, ktorú ste už dávno dokončili, a hra potichu klesne pod 100 %. Program si pamätá vaše dokonalé hry, porovnáva ich so Steamom a dá vedieť, keď sa to stane. S kľúčom Web API sa pýta samotného Steamu; bez neho číta len súbory klienta Steam na tomto PC, takže niektoré zmeny sa ukážu neskoro.

- **Program stráži vaše dokonalé hry:** keď vývojár pridá achievementy do hry, ktorú ste dávno dokončili, alebo niektoré vynuluje, hra potichu klesne pod 100 %. Teraz dostanete správu a zoznam ukáže, ktorá hra to bola, kedy sa to stalo a koľko achievementov chýba.
- **Späť na 100 %:** zvolíte, či si režim achievementov takéto hry vezme hneď, počká niekoľko dní, alebo ich nechá na vás. Tlačidlo v zozname mu po otázke odovzdá jednu hru alebo všetky.
- **Opravené:** na raz dokončenú hru sa režim achievementov už nikdy nepozrel, takže neskoršie achievementy zostali navždy zamknuté.
- **Všetko sa dá nastaviť:** ako často sa pozerá, čo sa hlási a od koľkých nových achievementov, hry z Rodiny Steam, správy na PC aj v telefóne.
- **Android a iPhone:** rovnaký zoznam s rovnakými tlačidlami na stránke achievementov a na úvodnej stránke, hneď ako je nejaká hra otvorená.

## Najrýchlejších 100 %, hľadanie návodov a achievementy v čase (1.6.5)

- **Ktorá hra je takmer hotová?** *Najrýchlejších 100 % …* v prehľade a v štatistikách zoradí vaše nedokončené hry podľa toho, koľko ešte stojí v ceste, z celosvetových podielov achievementov, ktoré ešte potrebujete. Náročnosť je počet bodov na porovnanie hier, nie počet hodín.
- **Návod ku každému achievementu:** *Hľadať návod* otvorí hľadanie presne tohto achievementu na Steame, Googli, DuckDuckGo, Bingu, YouTube alebo na vašej vlastnej adrese.
- **Achievementy v čase:** stĺpcový graf v štatistikách ukazuje vaše odomknutia za deň, týždeň, mesiac alebo rok, s najlepším dňom a počtom dní za sebou. S kľúčom API pochádzajú časy zo Steamu, bez neho zo súborov klienta Steam na tomto PC. Každá možnosť je v nastaveniach (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Zoznamy

Karty **Všetko / Otvorené / Hotovo / Skontrolované / Preskočené**. *Skontrolované* sú hry, kde sa nič nedalo odomknúť (napr. achievementy chránené serverom).

- **Skúsiť chránené znova:** karty achievementov majú nové tlačidlo *🔁 Skúsiť chránené znova (n)*, podobne ako *Skúsiť preskočené znova* pri bezplatných balíkoch. Každý titul zo *Skontrolované* vráti do *Otvorené* a ďalší beh achievementov ho znova porovná s aktuálnym zoznamom Steamu. Achievementy, ktoré Steam označuje ako chránené (len server), stále nedokáže odomknúť žiadny nástroj – nový pokus pomôže, keď bola hra aktualizovaná alebo predtým niečo zlyhalo. (0.9.4) Od verzie 0.9.6 sa tlačidlo *🔁 Skúsiť znova ▾* ukazuje len na karte *Skontrolované*, oddelene a bez čísla; jeho ponuka obsahuje všetky chránené tituly a jeden titul skúsite znova pravým tlačidlom.
- **Bez licencie:** po bezplatnom víkende, vrátení peňazí alebo požičaní zostane hra v zozname, no Steam ju už nespustí. Také hry sa počítajú ako skontrolované namiesto toho, aby zlyhali pri každom behu, a samy sa vrátia, keď ich budete vlastniť. (1.7.5)
- **Beh pokračuje ďalej:** Steam neodomkne achievementy z DLC, ktoré nemáte na účte, a program aj tak klopal na každý z nich. Teraz sa najprv opýta Steamu, vynechá ich, hru odškrtne, keď je všetko ostatné hotové, a jej miesto dá ďalšej. Vynechajú sa aj achievementy, ktoré vývojár archivoval. (2.4.5)
- **„Chýbajúce DLC“:** tlačidlo nad zoznamom achievementov ukáže každé také DLC s jeho hrou, počtom achievementov a cenou. Bezplatné sa otvorí v Steame jedným kliknutím; program sám nikdy nič nekúpi ani nepridá. (2.4.5)
- **Vráti sa sama:** keď je DLC na účte, 10 minút po jeho otvorení v Steame alebo po 7 dňoch je hra znova otvorená. Všetko sa dá nastaviť alebo vypnúť. (2.4.5)
- **Žiadna pauza po odmietnutí:** ak Steam achievement odmietne, program už pred ďalším nečaká. (2.4.5)
- **Čísla riadkov:** číslo úplne vľavo ukazuje miesto v zozname tak, ako je práve zobrazený. Je to len pomôcka pri posúvaní a nič nezoraďuje; poradie určuje ponuka. Dá sa vypnúť v nastaveniach. (1.7.6)

## Chránené achievementy

Niektoré hry majú achievementy na svojich serveroch. Program číta schému Steamu (`appcache/stats/UserGameStatsSchema_<id>.bin`) a preskočí ich namiesto toho, aby to skúšal znova a znova. Hry, ktoré Steam odmietne (napr. chybou pri spustení), sa v aktuálnom behu preskočia.

## Počty vopred

S kľúčom API vidíte hneď *odomknuté / spolu* pri každej hre a hry na 100 % sa preskočia samy. Bez kľúča majú počty len hry, ktoré má Steam už vo vyrovnávacej pamäti.

**Dva počty achievementov** (1.0.9): *Celá knižnica* počíta každý achievement každej vašej hry. *Ako profil Steam* vynechá hry označené v obchode „Steam is learning about this game“ – tie Steam nepočíta vo vitríne achievementov profilu ani medzi dokončené hry. Každý počet zapnete alebo vypnete v nastaveniach vedľa *Prirodzeného odomykania*. Prvá kontrola prečíta jednu stránku obchodu každé 2 sekundy a potom si výsledok pamätá (`profile_features_cache.json`). Hry, ktoré už stránku v obchode nemajú, sa nedajú skontrolovať a počítajú sa. Od verzie 1.1.3 nastavenia ukazujú, ako ďaleko kontrola je (*skontrolované hry: x z y*), a *Spustiť kontrolu odznova …* vyrovnávaciu pamäť úplne zmaže a skontroluje každú hru znova. Od verzie 1.1.3 sa číta stránka obchodu každej hry; „viac než 100 achievementov“ ani zberateľské karty nedokazujú, že sa hra počíta.

**Celý katalóg Steamu** (1.1.9): so zapnutým *Uložiť celý katalóg Steamu do vyrovnávacej pamäte* aplikácia kontroluje nielen vašu knižnicu, ale každú aplikáciu na Steame – najprv vaše hry, potom ostatné. Nové hry sú tak už známe, keď prídu. *Aktualizovať katalóg* sa pýta len na nové a zmenené aplikácie (aj samo raz denne), *Vytvoriť katalóg nanovo …* zmaže `steam_catalog.json` a `profile_features_cache.json` a začne od nuly. Prvý úplný beh trvá na pozadí asi dva dni. Potrebuje váš kľúč Web API a SteamID64.

**Všetko v katalógu** (1.2.0): katalóg drží aj údaje z obchodu o každej aplikácii – druh (hra, demo, DLC, mod, softvér, soundtrack …), cenu, zľavu a či má achievementy alebo zberateľské karty. Počty achievementov a kontrola profilu Steam sa zisťujú len pri aplikáciách s achievementmi. *Štatistika katalógu …* ukáže súčty.

**Kontrola profilu Steam opäť zahŕňa celý katalóg (najprv počty, 429 spomalí)** (1.2.8): hry, ktoré obchod označuje *Steam Achievements*, sa kontrolujú, aj keď ešte nie je známy ich presný počet, a kontrola vezme celý katalóg hneď, ako sú počty známe, namiesto čakania na údaje z obchodu.

**Potenciál achievementov** (1.2.0): karta Achievementy teraz ukazuje aj to, koľko achievementov by ste mohli mať, keby ste získali každý bezplatný balík a odomkli v ňom každý achievement (*Potenciál …*: vaše achievementy, bezplatné balíky, ktoré ešte nemáte, ich achievementy, súčet, čo je ešte otvorené a bezplatné balíky s najväčším počtom achievementov). Aplikácie, ktoré už vlastníte, sa počítajú raz.

**Tabuľka: čo je možné na celom Steame** (2.2.1): **Všetko na jeden pohľad:** malá tabuľka na karte Achievementy má tri riadky: *Knižnica*, *So všetkými bezplatnými balíkmi* a *Všetky hry na Steame*. Každý ukazuje hry, ich achievementy, čo už máte, a pod *Steam počíta* časť, ktorá sa objaví vo vašom profile. Každý riadok obsahuje ten nad ním. **Žiadne vymyslené čísla:** posledný riadok potrebuje uložený katalóg Steamu; dovtedy to povie namiesto toho, aby ukázal nulu. Kým nie sú všetky hry skontrolované, *≥* znamená „aspoň“. Hry, ktoré sa už nepredávajú, sú vynechané a poznámka povie, koľko achievementov to je. **Nastaviteľné:** tlačidlo *Tabuľka* ju zbalí a stĺpce, už nepredávané hry aj demá sa dajú prepnúť v nastaveniach. V nízkom okne má prednosť zoznam, kliknutie na tlačidlo tabuľku aj tak ukáže.

## Editor štatistík a achievementov (1.3.7)

Pravým tlačidlom na hru → *Upraviť štatistiky (zmeniť hodnoty) …* otvorí každú štatistiku hry: názov, aktuálnu hodnotu, predvolenú hodnotu a hranice, ktoré určuje hra. Ťuknite na riadok, napíšte novú hodnotu (fungujú `1 000`, `1,5` aj `1.5`) a stlačte *Uložiť*. Skôr než niečo odíde do Steamu, program overí pravidlá hry: pod minimom, nad maximom alebo nižšie než predtým pri štatistike, ktorá môže len rásť, sa zablokuje; väčší skok, než hra pri jednom uložení dovolí, alebo veľmi veľká zmena ukáže varovanie. 🔒 označuje chránené štatistiky (meniť ich smie len server hry), ⌀ priemerné hodnoty (len na čítanie).

Pred každým uložením idú staré hodnoty do `stats_backups/<AppID>/` v priečinku s údajmi; *Záloha …* ich vráti. *Vynulovať všetko …* (najprv zapnite v nastaveniach) vynuluje každú štatistiku a voliteľne aj každý achievement – Steam to vrátiť nevie. Všetky možnosti sú v *Nastavenia → Editor štatistík a achievementov*; pozrite [prehľad nastavení](sk-Settings-Reference).

## Sady achievementov s cieľmi (2.5.9)

- **Karta „Sady“:** pravým tlačidlom na hru → achievementy → „Sady“. Každá aktualizácia, DLC alebo trieda, ktorú Steam uvádza ako sadu, dostane vlastný riadok s pásikom, s tým, čo ešte chýba, a s tým, čo je nedosiahnuteľné.
- **Cieľ pre každú sadu:** 50 %, obyčajné číslo alebo 0, ak má sada zostať na pokoji. „Odomknúť po cieľ“ odomkne presne toľko, predvolene najprv tie najbežnejšie.
- **Beh sa toho drží:** keď je každá sada pri svojom cieli, hra sa odškrtne a jej miesto dostane ďalšia. Nový cieľ ju znova otvorí.
- **Aj ručne:** achievementy chýbajúceho DLC a archivované sú označené 🧩 a vynechajú sa, keď odomykáte sami, tak ako to beh robil už predtým.
- **Úprimný výsledok:** po uložení sa program pozrie znova a povie, koľko ich Steam vynechal, odmietol alebo vzal späť.
