# Ďalšie nástroje

Okrem idlovania prináša program malú skrinku s náradím. Väčšina je v **⚙ Nastaveniach** alebo na karte **🎁 Bezplatné balíky**.

## 🃏 Zberateľské karty (0.7.1)
Idluje hry, z ktorých ešte padajú karty, a každých 20 minút skontroluje vašu stránku odznakov (`cards_check_minutes`). Predvolene 4 hry naraz (`cards_parallel`). Potrebuje prihlásenie pre bezplatné balíky.

1.6.1: **Zbieranie kariet vo vašom poradí:** sedem poradí (najmenej zostávajúcich kariet, najmenej hrané, náhodne …) a voliteľné zahriatie, ktoré najprv nechá bežať veľa hier vedľa seba, kým im môžu padať karty.

### Všetky otvorené zberateľské karty v jednej obchôdzke, so správou, keď karta dorazí (3.0.4)

- **Jedna po druhej:** tlačidlo „Zberateľské karty“ vedľa zoznamu herného času prejde všetky hry, ktoré ešte majú karty. Hry pod 3 hodiny sa najprv spolu zahrejú, potom každá beží sama až do poslednej karty, zatvorí sa a spustí sa ďalšia. Pri viacerých hrách naraz dáva Steam karty len výnimočne.
- **Vidíte, keď je karta tu:** každá hra ukazuje, koľko kariet zostáva a približne kedy príde ďalšia. Zoznam uchováva, čo prišlo, s názvom a časom, a váš telefón dostane správu: pri každej karte, pri každej dokončenej hre, len na konci, alebo nikdy. Aplikácia v telefóne má na to stránku, ktorá obchôdzku aj spúšťa a zastavuje.
- **Herný čas a achievementy zatiaľ čakajú** a potom samy pokračujú, takže v tom čase nezbierajú hodiny. Ak to nechcete, vypnite „Medzitým pozastaviť herný čas a achievementy“; karty potom prichádzajú pomalšie.
- **Vaše vlastné čísla zostávajú:** ak ste predtým zmenili počet hier alebo zahrievanie, je vybraté „Vlastné čísla“. Všetci ostatní dostanú „Jednou obchôdzkou (odporúčané)“ namiesto štyroch hier naraz.

### Strážca kariet (3.3.1)

- Nová hra často prinesie zberateľské karty a nikto ich nezbiera, kým niekto nestlačí štart. Strážca kariet každých pár hodín prečíta stránku s vašimi odznakmi a zber spustí sám. Potrebuje webové prihlásenie (sessionid a steamLoginSecure). Ak ho zastavíte ručne, tie hry zostanú na pokoji, kým nepribudnú ďalšie karty.
- **Vypnutý, kým ho nechcete:** zvoľte, ako často sa pozerá, či zbiera alebo len povie, či sa počítajú všetky otvorené karty alebo len nové, koľko ich musí čakať a či má prednosť bežiaci herný čas.
- Karty potrebujú viac než dve hodiny herného času a tým sa končí nárok na vrátenie peňazí. So zapnutou ochranou vrátenia strážca čaká; ručné spustenie vždy vezme každú hru.
- **Aj v Androide a v iPhone:** stránka zberateľských kariet povie, kedy sa PC pozrelo naposledy, kedy sa pozrie znova a prečo čaká. Sú tam aj všetky nastavenia.

## 🛒 Inventár a trh (1.6.1)
- **Inventár a trh** (vedľa zberateľských kariet): všetky vaše predmety na Steame s najlacnejšou ponukou, s tým, čo dostanete po poplatkoch Steamu, s hodnotou v drahokamoch a s tým, či viac vynesie predaj alebo drahokamy. Odznaky ukazujú, ktoré karty chýbajú a koľko stoja. Vaše vlastné ponuky sa porovnávajú s najlacnejšou.
- **Chýbajúce karty u výmenného bota:** zoznam odznakov ukáže, ktoré chýbajúce karty má bot SteamCardExchange na sklade. Otvorte sadu a každá chýbajúca karta ukáže zásobu a cenu v kreditoch. Len sa ukazuje a odkazuje, aplikácia nikdy neposiela ponuku výmeny. Jedna požiadavka pokryje všetky hry a uchová sa 6 hodín. Beží, len keď si to vyžiadate, bez prihlásenia a bez údajov o účte. Filter, limity a automatické zisťovanie sa dajú nastaviť (`market_trade_*`). (1.9.1)
- **Predaj až po vašom áno:** je vypnutý, kým ho nepovolíte. Potom uvidíte presný zoznam s cenami a potvrdíte ho a Steam sa ešte raz opýta vo svojej aplikácii v telefóne. Jeden kus z každého predmetu a všetky lesklé karty zostanú, drahé predmety sa ponúkajú len po jednom, existuje denný limit a predaj, pri ktorom sa stratila odpoveď, sa nikdy nezopakuje.
- **Dá sa nastaviť:** cenové pravidlo, najnižšia cena, prestávky, limity a ďalšie (`market_*`, `cards_order`, `cards_warmup_*` v `config.json`). Vyskúšané s ukážkovými údajmi, ešte nie so skutočným predajom na Steame.

### Viac pre karty a trh (1.8.9)
- **Najvyššia nákupná objednávka:** inventár ukazuje, koľko by za predmet niekto zaplatil práve teraz. *Predať do nákupných objednávok …* predá hneď za túto cenu, ale len od podielu najlacnejšej ponuky, ktorý určíte (predvolene 70 %).
- **Nové ceny vašich vlastných ponúk:** program podľa vášho cenového pravidla vypočíta nové ceny a ukáže staré a nové vedľa seba. Zmení sa len to, čo potvrdíte. Určíte, ako nízko smie cena klesnúť, od akého veku a od akého rozdielu sa jej dotkne.
- **Balíčky kariet:** nová karta ukazuje, pre ktoré hry môžete vyrobiť balíčky, koľko drahokamov stoja a či sa to oplatí. Balíčky vyrobíte aj otvoríte priamo tam, po náhľade a vašom áno. Keďže ani jedno sa nedá vrátiť, oboje je vypnuté, kým to nepovolíte.
- **Vyskúšané len s ukážkovými údajmi:** nič z toho ešte nebolo skúšané na skutočnom účte Steam. Začnite jedným lacným predmetom.
- **„Neprihlásené“, hoci prihlásení ste:** Steam vydáva pre svoje komunitné stránky vlastné prihlásenie. Program si ho teraz vyzdvihne sám cez svoje prihlasovacie okno; predtým posielal prihlásenie z obchodu, ktoré tam Steam odmieta. Rovnakú príčinu malo zbieranie kariet a počet bezplatných výpredajových predmetov v pomocníkovi udalostí. Ak program ešte nemá uložené prihlasovacie okno, prihláste sa raz znova.

### Inventár ako samostatná stránka (1.9.3)
- **Všetko v jednom zozname:** nová stránka *Inventár* v hlavnom okne ukazuje všetky vaše inventáre na Steame spolu: karty, pozadia, emotikony, balíčky kariet aj predmety vašich hier. Každý so svojou hodnotou po poplatkoch Steamu, ako zoznam alebo spočítané podľa hry, s filtrami pre hru, druh, stav a cenu.
- **Vypratať všetko:** *Predať všetko zobrazené …* ponúkne, čo váš filter nechá. Predtým uvidíte každý predmet, počet kusov a čo dostanete po poplatkoch; bez vášho áno sa nič nepredá. Podľa účtu chce potom Steam každú ponuku potvrdiť vo svojej aplikácii v telefóne. Program vám to povie, urobiť to za vás však nemôže.
- **Obľúbené sú v bezpečí:** *Ochrániť / zrušiť ochranu* zabráni predaju predmetu, jeho premene na drahokamy aj otvoreniu. *Nikdy nepredávať predmety z tejto hry* vynechá celú hru. Predmety nad cenu, ktorú určíte (predvolene 2), sa ponúkajú len po jednom.
- **Vlastné pravidlá:** najnižšia cena, kusy, ktoré zostanú, druhy, denné limity, pauzy, stĺpce a dvojklik sa nastavujú priamo na stránke. Okno trhu má ďalej vlastné, opatrnejšie pravidlá. Zoznam sa dá uložiť ako súbor CSV.
- **Vyskúšané len s ukážkovými údajmi:** nič z toho ešte nebolo skúšané na skutočnom účte Steam. Začnite jedným lacným predmetom.

### História cien celého trhu (2.4.4)
- **„História cien celého trhu“ (predvolene vypnutá):** načíta, koľko stál každý z asi 460 000 predmetov, odkedy existuje: najprv vaše vlastné predmety, pomaly a bez vášho prihlásenia. Trvá to zhruba šesť až sedem týždňov behu a asi pol gigabajtu; oboje program vypočíta skôr, než začne. Po každom reštarte pokračuje, dá sa pozastaviť a počká, kým sa načíta váš inventár alebo zoznam trhu. Rozsah, poradie, obdobie, tempo a veľkosť sú možnosti.
- **„Ako často aktualizovať“:** vaše vlastné predmety (denne) a celý trh (každých 7 dní, predtým 30) majú teraz vlastný interval, od denného po ročný alebo len ručne. Skôr než sa celý trh začne načítavať každý deň, program vás varuje číslami: asi 14 GB stiahnutých údajov za mesiac.
- **Raz načítané, ďalej zadarmo:** potom každá aktualizácia zoznamu trhu pridá novú cenu. Pohľad na trh má 30-dňový stĺpec a graf sa otvorí bez ďalšej otázky pre Steam.

### Výmena prebytočných zberateľských kariet s priateľmi (2.6.5)
- **„Výmena kariet“ v inventári:** aplikácia porovná vaše prebytočné karty s verejnými inventármi priateľov a uvedie výmeny kus za kus, vždy rovnaká hra a rovnaký druh. Ďalších ľudí môžete pridať ich odkazom na výmenu.
- **Len sa pozerá:** aplikácia nikdy neposiela, neprijíma ani nepotvrdzuje ponuku. Ukáže presný zoznam a otvorí stránku výmen Steamu vo vašom prehliadači; ponuku zostavíte, odošlete a potvrdíte sami. Správa do četu je pripravená na skopírovanie.
- **„Vymeniť karty“ v nastaveniach:** čo smie každý z vás dostať, koľko kusov zostane, lesklé karty, hotové odznaky, cenová hranica, vynechané hry a prestávka medzi dvoma inventármi. V úzkom okne inventár teraz ukazuje zoznam namiesto odrezaných kariet.

### Zoznam sledovaných s cenovým alarmom pre trh Steam (2.6.1)
- **„Zoznam sledovaných“ v inventári:** predmety naň dáte pravým tlačidlom, z vášho inventára alebo z celého trhu, alebo odkazom na stránku trhu. Pri každom zvolíte najnižšiu a najvyššiu želanú cenu, vzostup alebo pokles v percentách, obdobie a vlastný interval.
- **Len vám to povie:** alarm nikdy nič nekupuje ani nepredáva a Steamu sa pýta bez vášho prihlásenia. Zazvoní raz, je znova pripravený, keď sa cena vráti, a príde na PC aj do telefónu. V tichých hodinách počká, kým sa skončia.
- **„Cenový alarm“ v nastaveniach:** ako často kontroluje, ktorá cena platí, koľko kontrol za sebou treba, pripomienky, tiché hodiny a prestávka medzi dvoma otázkami. Pri veľkom zaťažení sám spomalí.

### Inventár si pamätá všetko (2.3.8)
- **Obsah aj ceny zostanú:** stránka inventára sa hneď otvorí s tým, čo poznala naposledy, aj offline alebo bez prihlásenia. Staré ceny zosivejú namiesto toho, aby zmizli. Za starú cenu sa nikdy nič nepredá; Steamu sa program najprv opýta znova.
- **„História ceny“:** pravým tlačidlom na predmet otvoríte jeho graf s počtom predaných kusov, 30-dňový stĺpec s trendom a export do CSV. „Hodnota v čase“ ukáže, akú hodnotu mal váš inventár deň po dni.
- **„Celý trh“ (predvolene vypnuté):** uloží do vyrovnávacej pamäte asi 460 000 predmetov s cenou a ponukami a dá sa v nich hľadať. Pýta sa pomaly a bez vášho prihlásenia, pamätá si svoje miesto a dá sa pozastaviť. Všetky hranice sú možnosti.

### Denník pre inventár (2.4.0)
- **Každý predmet má históriu (predvolene vypnuté):** po zapnutí si každé čítanie inventára s dátumom a časom zapíše, čo je nové, čo zmizlo, čoho je viac či menej a čo zdraželo či zlacnelo. Hra, ktorej inventár Steam nevydá, sa neráta ako zmiznutá. Čas pred zapnutím sa doplniť nedá.
- **„História“:** nový pohľad uvádza všetky zmeny; „Čo tam bolo v daný deň“ ukáže, čo ste v ktorýkoľvek deň mali a akú to malo vtedy hodnotu. Pravým tlačidlom na predmet a „Počet a cena v čase“ otvoríte jeho graf, zoznam a export do CSV.
- **Ako dlho, určíte vy:** 3, 7, 14 alebo 30 dní, 3 alebo 6 mesiacov, 1 rok, všetko alebo vlastný počet dní; pre všetky predmety alebo pre jediný. Kratší čas sa opýta, skôr než sa staršie záznamy zmažú. Inventár sa môže čítať sám každých 24 hodín, takže nevynechá ani deň.
- **Grafy** cien a hodnoty teraz ponúkajú aj 3, 7 a 14 dní a 6 mesiacov.

### Predaj celého inventára vlastným tempom (3.2.5)

- **Rýchlosť určujete vy:** skôr než predaj začne, náhľad sa opýta, ako často sa predmet ponúkne: každých 5, 10, 15, 30 alebo 60 sekúnd, alebo ľubovoľné číslo od 2 sekúnd do 1 hodiny (predvolene 10). Hneď ukáže, ako dlho všetko potrvá a kedy bude hotovo.
- **Aby Steam Guard stíhal:** ak chcete, urobte po určitom počte predmetov dlhšiu prestávku, počkajte, kým je priveľa ponúk nepotvrdených, a zvoľte poradie (ako v zozname, najprv najdrahšie alebo najlacnejšie, hra po hre). Potvrdzovanie zostáva na vás, v aplikácii Steam.
- **Kedykoľvek pauza:** pruh ukazuje, čo je ponúknuté, kedy príde ďalší predmet a ako dlho to ešte potrvá. Uprostred môžete pozastaviť, pokračovať, zastaviť alebo zmeniť rýchlosť. Čo už je ponúknuté, ponúknuté zostane.
- **Android a iPhone:** kým PC predáva, úvodná stránka ukazuje to isté s pauzou, zastavením a rýchlosťou. Telefón nikdy predaj nezačne ani nepotvrdí.

## 🧩 Kúpiť chýbajúce karty (3.2.7)
Vypočíta, koľko kusov každej karty vám ešte chýba do zvolenej úrovne odznaku, a otvorí stránku Steamu s vyplnenými počtami. Tlačidlo tam stlačíte sami; program nikdy nič nekupuje.

- **Správny počet každej karty:** na odznak 5. úrovne potrebujete päť kusov z každej. S 5 z 10 kariet dostanete päť kusov z každej chýbajúcej a štyri z každej, ktorú už máte. Kusy navyše a úrovne, ktoré už odznak má, sa odpočítajú.
- **Jedna sada alebo viac naraz:** vyberte sady ručne alebo prijmite návrh, napríklad len sady, ktoré ste začali, len hry s určitým počtom hodín, len toľko a toľko sád, alebo len do rozpočtu. Sady s jednou veľmi drahou kartou sa dajú vynechať.
- Na Steame skontrolujte ceny a stlačte tam tlačidlo. Steam zadá nákupné objednávky a potrebuje dosť peňazí v Peňaženke Steam. Kúpené karty sa týždeň nedajú predať ani vymeniť. Ešte otvorené nákupné objednávky sa tu nepočítajú.
- **Kde to nájdete:** tlačidlo „Kúpiť chýbajúce karty“ v inventári, medzi bezplatnými nástrojmi a v okne *Inventár, odznaky a trh*. „Do košíka na Steame“ otvorí stránku Steamu so všetkým vyplneným; ak sa to na jednu stránku nezmestí, stránky idú za sebou.
- **Aj v Androide a v iPhone:** „Kúpiť chýbajúce karty“ v štatistikách a na stránke zberateľských kariet. Počíta PC, telefón otvorí stránku Steamu vo svojom prehliadači, kde musíte byť prihlásení.
- **Všetky, nielen prvých desať:** PC teraz postupne číta ceny všetkých vyhovujúcich sád, či je telefón otvorený, alebo nie. Pýta sa dosť pomaly pre Steam, takže dlhý zoznam trvá niekoľko hodín, a po reštarte pokračuje tam, kde prestal. (3.9.8)
- **Stará cena zostáva viditeľná, aj s dátumom:** predtým po šiestich hodinách zmizla a vrátila sa ako „cena neznáma“. Košík sa ani teraz nikdy neplní starými cenami; PC sa najprv znova opýta Steamu. (3.9.8)
- **Vidíte, ako ďaleko to je:** PC aj telefón ukazujú napríklad „120 z 507“ a povedia, prečo cena ešte chýba. (3.9.8)
- **Dokončite, čo ste začali:** zoznam teraz ukazuje len to, čo ešte chýba do ďalšieho odznaku každej sady, takže z 22 kariet na sadu je hŕstka. Počet po zvolenú úroveň odznaku je vzdialený jedno ťuknutie. (4.0.1)
- **Zoraďte si to po svojom:** najmenej chýbajúcich kariet, najlacnejšie, najviac hrané alebo podľa názvu, teraz aj v telefóne. (4.0.1)
- **Čo to prinesie:** stránka povie, koľko odznakov a približne koľko peňazí treba na ďalšiu úroveň Steamu a koľko XP dajú všetky otvorené sady spolu. Kompletné sady a karty, ktoré ešte padajú zadarmo, sa rátajú zvlášť. (4.0.1)

## 🏅 Vaša úroveň Steam a najlacnejšia cesta nahor (3.3.5)

- **Kde ste:** okno „Úroveň Steam“ na karte Bezplatné balíky ukazuje vašu úroveň, vaše XP a koľko chýba. Povie aj, odkiaľ vaše XP pochádzajú a čo vám vyššia úroveň dá: viac miesta v zozname priateľov, novú vitrínu každých desať úrovní a častejšie balíčky kariet.
- **Najlacnejšia cesta nahor:** zvoľte ďalšiu úroveň, ďalšiu celú desiatku alebo vlastnú úroveň. Program vyberie odznaky, ktorých chýbajúce karty stoja najmenej, na začiatok dá tie, ktoré z kariet, čo už máte, vyrobíte zadarmo, a spočíta cenu.
- **Vaše pravidlá:** cenový limit na jednu úroveň odznaku a jeden na všetko spolu, ako vysoko smie odznak ísť, s lesklými kartami alebo bez nich. Hry, z ktorých vám ešte padajú karty, sa vynechajú, pokiaľ ich tam nechcete.
- **Nič sa nekúpi samo:** otvorí sa stránka samotného Steamu s chýbajúcimi kartami a tlačidlo tam stlačíte vy. Pred ďalším nákupom sa tá sada prečíta znova, aby sa nič nekúpilo dvakrát.
- **Aj v Androide a v iPhone:** stránka „Úroveň Steam“ v knižnici ukazuje úroveň, cieľ aj zoznam. Telefóny, ktoré smú PC ovládať, ho vedia nechať znova sa opýtať Steamu a hľadať lacnejšie sady. Na PC určíte, ktoré telefóny to vidia.
- Potrebuje váš kľúč Steam Web API a verejný profil a na cestu s kartami vaše prihlásenie na webe Steamu. Ak chcete, program sa pravidelne pozrie a povie vám o každej novej úrovni; vypnuté, kým to nezapnete.
- **Už žiadny prázdny zoznam bez slova (3.7.5):** ak cesta na ďalšiu úroveň nič neponúka, aplikácia pre PC aj v telefóne teraz povie prečo a čo pomôže, napríklad preto, že vaše odznaky sú hotové alebo že z hier ešte padajú karty zadarmo. Ak Steam stránku znova prestavia, povedia aj to.

## 🩺 Kontrola Steamu si všimne, keď Steam niečo zmení (3.3.7)

- **Čo robí:** Steam niekedy prerobí svoje stránky bez slova a potom niektorý zoznam v tomto programe zostane prázdny. Okno „Kontrola Steamu“ na karte Bezplatné balíky položí Steamu 26 otázok, ktoré program kladie aj inak, a pri každej ukáže, či je odpoveď podľa očakávania a čo ju potrebuje.
- **Povie vám, čo je naozaj zle:** Zmenil Steam niečo, vypršalo prihlásenie, nie je prijatý váš kľúč Web API, je váš profil súkromný, alebo má Steam len chvíľkový výpadok? Každý riadok má vysvetlenie zrozumiteľnými slovami a čo môžete urobiť.
- **Správa na skopírovanie:** jedno tlačidlo skopíruje výsledok ako text, aby oprava mohla začať na správnom mieste. Nie je v nej kľúč, názov účtu ani nič z vašich odpovedí.
- **Ak chcete, samo od seba:** program sa pravidelne pozrie a povie vám, keď Steam odpovedá inak, a znova, keď to funguje. Ozve sa, až keď to isté nájde druhý pohľad, takže krátke zaváhanie zostane potichu. Vypnuté, kým to nezapnete.
- **Aj v Androide a v iPhone:** stránka „Kontrola Steamu“ v knižnici ukazuje každý riadok, najprv to, na čo sa treba pozrieť. Telefóny, ktoré smú PC ovládať, vedia kontrolu spustiť. Na PC určíte, ktoré telefóny ju vidia.
- Len číta: nič sa nekupuje, nepredáva ani nemení. Otázky, ktoré potrebujú váš kľúč alebo prihlásenie, sa vynechajú, ak ich niet, a každú môžete odškrtnúť.

## 💖 Zoznam želaní a alarm zliav (0.7.5)
*Zoznam želaní …* na karte Bezplatné balíky: váš zoznam želaní s dnešnými cenami, zľavami a koncom výpredaja. **Alarm zliav** kontroluje každých N hodín (`wishlist_check_hours`) a zapíše riadok do protokolu, keď hra dosiahne vašu najmenšiu zľavu (`wishlist_min_discount`, predvolene 50 %) alebo cenový limit (`wishlist_max_price`). Každá cena sa nahlási raz.

### Želané ceny pre váš zoznam želaní (3.3.3)

- **Povedzte svoju cenu:** každá hra na vašom zozname želaní môže mať vlastnú cenu, najmenšiu zľavu alebo „len za najnižšiu cenu“. Keď sa to splní, dozviete sa to. Všetky ostatné hry sa riadia vašimi všeobecnými pravidlami a jednotlivé sa dajú stíšiť.
- **Je to naozaj lacné?** Zoznam ukazuje najnižšiu cenu vedľa dnešnej. S vaším vlastným bezplatným kľúčom IsThereAnyDeal je to najnižšia cena, akú kedy Steam pýtal; bez neho program používa ceny, ktoré videl sám.
- **Povedané raz a včas:** správa na PC, v telefóne a ak chcete, aj na Discorde a podobne, každá ponuka raz. Ak chcete, dostanete aj pripomienku pár hodín pred koncom ponuky. Doteraz bol len riadok v protokole. Program nikdy nič nekupuje.
- **Aj v Androide a v iPhone:** stránka „Zoznam želaní a alarm zliav“ v knižnici ukazuje ceny, najnižšie ceny a kedy ponuka končí, s hľadaním a filtrami. Telefóny, ktoré smú PC ovládať, tam vedia nastaviť želané ceny. Na PC určíte, ktoré telefóny zoznam vidia, a telefón si nič nenecháva.

## 📅 Kalendár vydaní (2.8.1)
Ukazuje, kedy vyjdú hry z vášho zoznamu želaní na Steame, a dá vedieť vopred. Pri niektorých hrách Steam uvádza presný deň, pri iných len mesiac, štvrťrok alebo rok; tie stoja pod mesiacom, lebo kalendár si deň nikdy nevymýšľa. Prihlásenie netreba, ale zoznam želaní musí byť verejný alebo musí byť zadaný kľúč Web API.

- **Váš zoznam želaní ako kalendár:** *Bezplatné balíky → Kalendár vydaní* ukazuje každú hru v deň, keď vychádza, s jej obrázkom, mesiac po mesiaci alebo ako zoznam s odpočtom. Jedno kliknutie otvorí stránku v obchode.
- **Povie vám to včas:** správu dostanete deň vopred, keď hra vyjde, keď sa oznámi dátum a keď sa posunie. Na PC, v telefóne a ak chcete, aj na Discorde a podobne. Jednotlivé hry sa dajú stíšiť.
- **Nikdy si deň nevymyslí:** ak Steam uvádza len mesiac, štvrťrok alebo rok, hra je pod mesiacom, a nie na vymyslenom dni.
- **Vezmite si ho so sebou:** všetky presné dni sa dajú uložiť ako súbor kalendára pre Kalendár Google, Outlook alebo telefón. Prihlásenie netreba, zoznam želaní však musí byť verejný alebo musí byť zadaný kľúč Web API.

## 📰 Novinky o vašich hrách (3.2.4)
Poznámky k aktualizáciám a novinky od tvorcov vašich hier, ako ich zverejňuje Steam. Netreba prihlásenie ani kľúč. Steamu sa pýtame hru po hre: často na to, čo hráte, na ostatné zriedka.

- **Jeden zoznam pre všetky vaše hry:** tlačidlo „Novinky o vašich hrách“ na stránke *Štatistiky* ukazuje poznámky k aktualizáciám a oznámenia hier, ktoré máte, najnovšie ako prvé. Len poznámky k aktualizáciám, len neprečítané, len hry s hviezdičkou, alebo hľadanie. Text čítate priamo v aplikácii, vo vašom jazyku, ak ho tvorcovia preložili. Pravé tlačidlo na bežiacej hre otvorí jej vlastné novinky.
- **Povie vám, keď chcete:** dajte obľúbeným hrám hviezdičku a dostanete správu, keď sa objaví niečo nové, na PC, v telefóne a ak chcete, aj na Discorde a podobne. Viac príspevkov sa zhrnie do jednej správy.
- **Šetrné k Steamu:** žiadne prihlásenie, žiadny kľúč. Aplikácia sa pýta hru po hre, najviac 240-krát za hodinu: často na to, čo hráte, zriedka na zvyšok. Pri veľkej knižnici trvá deň či dva, kým sa na každú hru raz opýta. Ako často a pri ktorých hrách, sa dá nastaviť.
- **Android a iPhone:** rovnaký zoznam sa otvára zo stránky *Knižnica* v aplikácii a stránka každej hry vedie k jej vlastným novinkám. Čo prečítate na jednom zariadení, je prečítané na všetkých.

## 🔑 Uplatnenie kľúčov (0.7.4)
Vložte naraz veľa kľúčov Steam; program ich uplatní jeden po druhom a rešpektuje limit Steamu. Zoznam výsledkov (`keys_redeemed.json`) ukladá kľúče len **skryté**.

## 💾 Uložené hry (0.7.8)
Vypíše každú hru s uloženými hrami v Steam Cloude na tomto PC. Zálohujte vybrané alebo všetky hry ako ZIP, nechajte si najnovších N na hru (`savegame_keep`), obnovte ktorúkoľvek zálohu. Pred každou obnovou sa najprv zálohujú súčasné súbory. Presun na iný PC: skopírujte priečinok so zálohami, vyberte ho tam a obnovte.

**Miesta uložených hier aj mimo Steam Cloudu (1.3.9):** s databázou Ludusavi (otvorený manifest, sťahuje sa na požiadanie, ukladá sa do vyrovnávacej pamäte, týždenne sa aktualizuje podľa ETag) nájde okno uložené hry aj v AppData, Dokumentoch, priečinku hry a v registri. Každé miesto sa ukladá prenosne (`<winAppData>/…`), takže obnova funguje aj na inom PC. Možnosti: ktoré hry, miesta uložených hier/nastavení, iné systémy, Proton, register, bezpečnostné poistky, ďalšie priečinky hier – základný pohľad a k nemu „Rozšírené“. Licencia: Ludusavi Manifest MIT, údaje PCGamingWiki CC BY-NC-SA 3.0.

**Editor uložených hier (1.4.1):** *✏ Upraviť uloženú hru…* otvorí súbory uloženej hry vybraného titulu a mení jednotlivé hodnoty: JSON, INI/CFG, XML, plist, SQLite, Unity PlayerPrefs v registri a uložené hry zbalené cez gzip/zlib v ich vlastnom formáte, všetko ostatné ako hex (hľadanie čísel a textu, úprava bajtov). Zapíšu sa len zmenené hodnoty, zvyšok zostane bajt po bajte rovnaký. Pred každým uložením sa súbor skopíruje do `savegames/editor/<AppID>/` (*Vrátiť späť* ho prinesie naspäť); ak hra medzitým súbor zmenila, nič sa nezapíše. Hru najprv zatvorte. 22 možností (`save_editor_*`).

**Nová hlavná karta *💾 Uložené hry* (1.4.7):** každá hra vašej knižnice v jednom zozname a vedľa nej uložené hry nájdené na tomto PC (priečinky Steam Cloudu a miesta z Ludusavi): zdroj, súbory, veľkosť, posledná zmena a doterajšie zálohy. Hľadajte podľa názvu alebo AppID, ukážte všetky hry, len tie s uloženými hrami alebo len tie bez nich a zoraďte podľa názvu, poslednej zmeny, veľkosti alebo AppID – bez ohľadu na to, čo idluje. *✏ Upraviť uloženú hru…*, *💾 Zálohovať teraz*, *📂 Otvoriť priečinok* a *Ukázať miesta* platia pre vybranú hru; *📄 Otvoriť ľubovoľný súbor…* otvorí uloženú hru, ktorú hľadanie nenašlo. Predtým bol editor uložených hier štyri kliknutia hlboko pod *Nastavenia → Extra → Uložené hry*. *✏ Upraviť uloženú hru…* otvorí editor hneď pre danú hru, *🗂 Uložené hry …* otvorí okno záloh s už vybranou hrou. Hľadať automaticky pri otvorení karty, uvádzať aj uložené hry titulov mimo knižnice, ukazovať zálohy a čo robí dvojité kliknutie (upraviť, ukázať miesta, otvoriť priečinok, zálohovať). Uložené v `config.json` (`savetab_*`).

**Uložené hry zrozumiteľnými slovami, ponuka cheatov a mody (1.5.7):**
- **Peniaze namiesto hatlaniny:** peniaze, skúsenosti, sušienky či gule sa ukazujú ako zrozumiteľné hodnoty s rýchlymi tlačidlami (+1 000 000, ×10, Max) a hotovými cheatmi ako „opraviť všetko“ alebo „všetky schopnosti“. Prvé hry: Euro Truck Simulator 2, American Truck Simulator, Cookie Clicker, Geometry Dash, Buckshot Roulette, Farming Simulator 17.
- **🎮 Cheaty a zrozumiteľný text:** toto nové tlačidlo na karte Uložené hry uvádza aj kódy, príkazy konzoly a možnosti spustenia, ktoré majú samotné hry (GTA IV, Skyrim, Fallout 4, Half-Life 2 …, spolu 20 hier), a vie na miesto vložiť dokončenú uloženú hru (Tomb Raider 2013, Just Cause 2).
- **Mody z ich vlastného repozitára na GitHube:** nainštalujú, aktualizujú a odstránia sa jedným kliknutím, ako prvý Buckshot Mod Menu. Inštalátor sa spustí, len keď jeho kontrolný súčet súhlasí s tým, ktorý uvádza GitHub.
- **Len offline:** online hry a hry s ochranou proti cheatom zostávajú zamknuté. Každá uložená hra sa pred zmenou zálohuje a potom znova prečíta. Hodnoty kamiónov boli overené na skutočných uložených hrách, ešte však nie v bežiacej hre. Možnosti: `cheats_*` v `config.json`, vrátane vlastných opisov hier.

**Uložené hry titulov mimo Steamu, bezpečnejšie ukladanie v registri (2.5.5):**
- **Hry mimo Steamu:** karta *Uložené hry* teraz nájde aj uložené hry z hier, ktoré ste do Steamu pridali sami, a z hier v priečinkoch, ktoré uvediete. Vyhľadá ich v databáze Ludusavi (asi 2 700 hier, ktoré nie sú na Steame, a k tomu tie, ktoré existujú aj inde).
- **Vlastné hry:** pre všetko, čo žiadny zoznam nepozná, zadajte názov a vyberte priečinky alebo súbory. Zálohovanie aj obnovenie fungujú ako pri každej inej hre. Celé disky a priečinky ako Dokumenty sa odmietnu.
- **Register sa obnovuje bezpečne:** pred obnovením sa teraz zálohujú aj súčasné kľúče registra a otázka ich vypíše. Zapisujú sa len kľúče, ktoré databáza priraďuje tejto hre; všetko ostatné v zálohe zostane vonku. Ak je jedna časť zálohy pokazená, nezmení sa vôbec nič.
- **Koniec polovičných hodnôt:** hry v Unity ukladajú niektoré čísla v nezvyčajnej podobe, ktorú zálohy predtým rozrezali napoly. Teraz sa uchovajú bajt po bajte. Nové možnosti: aj kľúče pre všetkých používateľov, ponechať novšie hodnoty alebo obnoviť presne, hranica veľkosti. Záznamy v registri pri hrách, ktoré v Linuxe bežia cez Proton, zatiaľ pokryté nie sú.

### Uložené hry sa zálohujú samy (3.3.4)

- **Hrať, skončiť, zálohované:** keď dohráte hru, program skopíruje jej uložené hry. Najprv ich porovná s poslednou zálohou, takže ak sa nič nezmenilo, nekopíruje sa nič dvakrát.
- **Upratuje po sebe:** pri každej hre zostane päť automatických záloh, alebo koľko chcete. Nastaviť sa dá aj vek a limit miesta, ktoré zaberú. Najnovšia zostane vždy a ručne urobené zálohy to nikdy nezmaže.
- **Vaše pravidlá:** všetky hry, len niektoré, alebo všetky okrem niektorých. Ak chcete, zálohuje aj pri spustení hry alebo každých pár minút počas hrania. Tlačidlo „Zálohovať, čo sa zmenilo“ to urobí naraz pre všetky hry. Dozviete sa o tom, len keď sa niečo pokazí, po každej zálohe, alebo nikdy.
- **Aj v Androide a v iPhone:** stránka „Uložené hry“ v knižnici ukazuje, ktoré hry majú zálohy, z kedy a aké veľké. Telefóny, ktoré smú PC ovládať, tam vedia zálohu spustiť. Do telefónu nikdy nejde žiadny súbor a zálohy sa vracajú len na PC.
- Funguje to, kým program beží, pri hrách, ktoré spúšťate cez Steam. Na Macu Steam neprezradí, ktorá hra beží, takže tam funguje len tlačidlo. Vypnuté, kým to nezapnete v nastaveniach.

## 💽 Miesto na disku a inštalácie (0.7.6)
Každý priečinok knižnice Steam s voľným miestom, každá nainštalovaná hra podľa veľkosti a posledného hrania, *Otvoriť priečinok*, *Odinštalovať v Steame*. **Zvyšky** (vyrovnávacia pamäť shaderov, súbory Workshopu, opustené sťahovania hier, ktoré sú preč) idú len do **koša** – nikdy sa nemažú natrvalo, nikdy nie priečinok hry.

### Ktoré hry môžu ísť preč, keď je disk plný (3.4.0)

- **Idlovanie nie je hranie:** Steam píše „naposledy hrané: dnes“ pri každej hre, ktorá idlovala. Program najprv odpočíta vlastné idlovanie, takže uvidíte, čoho ste sa naozaj roky nedotkli.
- **Len toľko, koľko treba:** poviete, koľko GB má byť voľných. Program označí presne toľko hier, koľko na to treba, najprv veľké, ktoré ste dlho nehrali, a ešte predtým započíta, čo Steam zabudol zmazať.
- **Odinštaluje Steam:** vyberáte vy, Steam sa pri každej hre ešte raz opýta. Zoznam ukazuje, ktoré hry majú zálohu uložených hier, a jedno tlačidlo najprv urobí tie chýbajúce. Hru môžete idlovať aj bez inštalácie.
- **Vaše pravidlá:** varovať pod určitým počtom GB alebo podielom disku; navrhovať najprv najväčšie, najdlhšie nehrané alebo najmenej hrané; nedávno hrané, nové a často hrané hry zostávajú; jednotlivé hry a disky sa dajú natrvalo vynechať.
- **Aj v Androide a v iPhone:** stránka „Uvoľniť miesto“ v knižnici ukazuje každý disk a rovnaký zoznam. Telefóny, ktoré smú PC ovládať, vedia hru ochrániť. Z telefónu sa nedá nič odinštalovať.
- Zoznam je v okne „Inštalácia a miesto na disku“ na karte „Uvoľniť miesto“. Správa o takmer plnom disku je vypnutá, kým ju nezapnete v nastaveniach v časti „Uvoľniť miesto na plných diskoch“. Odpočítať sa dá len idlovanie, ktoré si tento program zapísal.

## 🗂 Upratanie kolekcií (0.8.0, voliteľné)
Vytvára ďalšie kolekcie Steamu podľa pravidiel, ktoré zaškrtnete: žáner, skupiny herného času, nainštalované, bezplatné licencie, 100 % achievementov. **Samo od seba sa nedeje nič.** Vašich vlastných kolekcií sa nikdy nedotkne – program zapisuje len kolekcie s vlastnou predponou (`SIA · `). Steam musí byť zatvorený; najprv sa vytvorí záloha, *Obnoviť zálohu* to vráti späť.

### Kolekcie, ktoré sa samy plnia podľa pravidiel (1.5.3)
- **„Všetky demá“, „všetko so 100 % achievementov“, „všetko s hodnotením 90 % a viac“:** v časti *🏷 Upratať kolekcie* drží každé pravidlo naplnenú jednu kolekciu Steamu, alebo jednu na žáner, hlavnú značku, hodnotenie, typ, rok vydania či vývojára.
- **Šablóny a editor pravidiel:** 16 hotových pravidiel v časti *Zo šablóny*, alebo vlastné z 28 podmienok (typ, žáner, značky, hodnotenie, achievementy, herný čas, cena, Steam Deck, vlastné kolekcie …), spojené cez „všetky“ alebo „aspoň jednu“. Najmenšia veľkosť, „len najlepších 20“ a výnimky sú v časti *Rozšírené*; počet vyhovujúcich hier sa ukazuje naživo.
- **Nič bez náhľadu a zálohy:** náhľad pomenuje každú hru, ktorá príde (＋) alebo odíde (−), zapisujú sa len zmenené kolekcie a záloha sa najprv porovná s originálom. Kým chýbajú údaje z obchodu, zápis je zamknutý. Vašich vlastných kolekcií sa to nikdy nedotkne.
- **V pravidlách kolekcií (1.9.0):** čas prejdenia, koľko z neho ste už odohrali, počet dní od posledného hrania a ProtonDB sú nové podmienky, takže „overené pre Steam Deck a pod 10 hodín“ je jedno pravidlo. K novým šablónam patria *Zvládnuté* (100 % achievementov a odohrané dlhšie, než trvá prejdenie) a *Opustené* (začaté, nedokončené a celé mesiace nedotknuté). ProtonDB sa pýta vždy len na jednu hru a len pri hrách, ktoré splnia všetky ostatné podmienky. Odpovede sa uchovajú. Kým nejaké hodnotenie chýba, zápis kolekcií zostane zamknutý, takže žiadna hra nevypadne omylom. Časy prejdenia prichádzajú z IGDB s vaším vlastným bezplatným kľúčom alebo z časov, ktoré ste napísali sami.

## 🧹 Zvyšky po Steame
Odstráni prázdne priečinky `shadercache` a osirelé kľúče registra odinštalovaných hier (predvolene zapnuté, `cleanup_steam_leftovers`). Tlačidlá *Upratať zvyšky po Steame teraz* a *Reštartovať Steam*.

## 👥 Účty Steam (1.5.9)
- **Jedno kliknutie namiesto prihlasovania:** *Nastavenia → Účty Steam* uvádza účty, ktoré si Steam na tomto PC už pamätá. Program zastaví, čo beží, zatvorí Steam, nastaví druhý účet a Steam znova spustí. Heslá sa nikdy nečítajú, nepýtajú ani neukladajú.
- **Každý účet si nechá svoje:** dokončené hry, história bezplatných balíkov, nastavenia herného času a achievementov, výnimky, kľúč Web API aj prihlásenie do obchodu patria jednému účtu a vrátia sa, keď sa vrátite vy. Čo sa drží oddelene, zvolíte sami. Keď prepne jeden program, druhý sa pridá.
- **Nič sa nestratí:** obe nastavenia Steamu sa pred každým prepnutím zálohujú a pri chybe vrátia, prepnutie prerušené pádom sa dokončí pri ďalšom spustení a program potom skontroluje, kto sa naozaj prihlásil.
- **Po prepnutí** sa predvolene nespustí nič; ak chcete, tak to, čo bežalo predtým, alebo čo naposledy bežalo na tom účte. V časti *Rozšírené*: časy čakania, počet záloh, režim offline, spustiť Steam minimalizovaný, ukazovať prihlasovacie mená (`account_*` v `config.json`).
- Pridanie účtu: v Steame zvoľte „Zmeniť účet“ (nie „Odhlásiť sa“), raz sa prihláste a zaškrtnite „Zapamätať si ma“.

## 🎪 Udalosti Steam (1.6.2)
- **Čo sa deje a čo je ešte otvorené:** *Nastavenia → Udalosti Steam* ukazuje aktuálny výpredaj na Steame, koľko z jeho bezplatných predmetov už máte, čo sa dnes urobilo a termíny najbližších výpredajov, festivalov a Next Festu.
- **Najprv pripomienka:** predvolene vám program len povie, na tomto PC aj v telefóne, a každá správa príde raz. Ak to povolíte, každý deň prejde vašu frontu objavov, ale len kým za to výpredaj niečo dáva, a s prestávkou po každej hre. Vezme aj bezplatnú nálepku dňa, ak ju výpredaj má.
- **Nikdy peniaze, body ani hlasy:** nič sa nekupuje, žiadne body sa neminú a hlas v Cenách Steam zostáva váš. Hry z fronty sa potom počítajú ako videné. Ak Steam niečo zmení, program to povie a prestane, namiesto toho, aby hádal.
- **Veľa možností** v časti *Rozšírené*: ktorá fronta, koľko denne, prestávka, denná doba, ktoré správy, koľko dní vopred (`event_*` v `config.json`). Oba programy zdieľajú postup, takže sa nič neurobí dvakrát. Skontrolované so simulovaným Steamom; kroky, ktoré potrebujú prihlásenie, ešte na skutočnom účte nebežali.
- Telefón potrebuje aplikáciu vo verzii 1.6.2 a správu ukáže v jazyku programu na PC. Pomocník beží v oknách oboch programov, nie v režime servera.

## 📸 Snímky obrazovky a súbory Workshopu v jednom okne (1.6.3)
- **Každá snímka obrazovky na tomto PC:** zoradené podľa hry, s náhľadom, hľadaním, filtrami a veľkosťou. Názvy hier pochádzajú z vášho PC, takže to funguje aj offline.
- **Mazanie so záchrannou sieťou:** Steam musí byť zatvorený, program sa najprv opýta a každý obrázok ide do záložného ZIP. Jedno kliknutie všetko vráti, aj záznam v zozname Steamu.
- **Exportovať a pridať:** uložte obrázky ako ZIP alebo priečinok s čitateľnými názvami, alebo vložte vlastné obrázky PNG a JPG do zoznamu snímok Steamu. Program nič nenahráva ani nezverejňuje, to robíte v Steame sami.
- **Workshop:** každý stiahnutý predmet s názvom, veľkosťou a stavom: aktuálny, čaká novšia verzia, chýba, odstránený z Workshopu. Zvyšky hier, ktoré už nie sú nainštalované, idú po otázke do koša.
- **Možnosti:** `shots_*` a `workshop_*` v `config.json`. Zatiaľ vyskúšané len s vymyslenými priečinkami Steamu, nie so skutočným.

### Snímky obrazovky sa samy kopírujú do vášho priečinka (3.3.8)

- **Stlačte F12, hrajte ďalej, nájdite to znova:** Steam skrýva snímky obrazovky v priečinkoch s číslami namiesto názvov. Keď dohráte, program dá kópiu každej novej do vášho priečinka, s čitateľným názvom ako „Half-Life 2 2026-12-28 21-04-10.jpg“ a s jedným priečinkom na hru.
- **Cestou záloha vo vašom cloude:** zvoľte priečinok, ktorý synchronizuje Proton Drive, OneDrive alebo iná služba, a obrázky skončia aj tam. Program sám nič nenahráva.
- **Originály zostávajú, aké sú:** priečinok Steamu sa len číta a vo vašom priečinku sa nikdy nič nemaže ani nenahrádza. Obrázok, ktorý tam už je, sa neskopíruje dvakrát a kópia, ktorú vyhodíte, sa nevráti.
- **Vaše pravidlá:** všetky hry, len niektoré, alebo všetky okrem niektorých; zoradené podľa hry, roka alebo mesiaca; aj obrázky, ktoré už máte, alebo len nové. Program nechá na disku miesto, 1000 MB, ak nezvolíte inak, a ozve sa, len keď sa niečo pokazí.
- **Aj v Androide a v iPhone:** stránka „Snímky obrazovky“ v knižnici ukazuje, koľko obrázkov má každá hra a koľko z nich má kópiu. Telefóny, ktoré smú PC ovládať, vedia nechať skopírovať nové. Malé náhľady v telefóne sú vypnuté, kým ich nepovolíte na PC, lebo na snímkach môžu byť čety alebo mená.
- Funguje to, kým program beží, a je to vypnuté, kým to nezapnete v nastaveniach v časti „Kopírovať snímky obrazovky automaticky“ alebo v okne „Snímky a Workshop“. Obrázky skrytých hier sa vynechajú, pokiaľ ich nechcete.

## 🖼️ Obrázky celého obchodu Steam vopred (1.7.4)
- **Celý obchod na vašom disku:** možnosť v Nastaveniach načíta obrázky všetkých stránok obchodu Steam do jedného súboru. Hľadanie v obchode aj bezplatné balíky potom ukážu obrázky hneď, aj bez internetu. Predvolene vypnuté.
- **Veľkosť poznáte, skôr než začnete:** program načíta pár skutočných obrázkov a povie vám, koľko miesta a času zvyšok potrebuje. Namerané v decembri 2026 pre celý obchod: asi 12 GB v bežnej veľkosti, 3 GB v malej, 25 GB vo veľkej, niekoľko hodín na pozadí.
- **Vaša voľba:** celý obchod, len vaša knižnica alebo len váš zoznam želaní; hry, DLC, demá a ďalšie; veľkosť obrázkov, priečinok, limit v GB, rýchlosť a denná doba (`spic_*`). Kým sami hráte, má pauzu.
- **Zastaviť a pokračovať:** pozastavte kedykoľvek, po reštarte pokračuje tam, kde prestal. Oba programy zdieľajú súbor a ten istý obrázok nikdy nenačítajú dvakrát. Pred zmazaním sa vždy opýta.
- **Viac pamäte na obrázky:** 256 MB namiesto 64, až do 8 GB (`qt_pic_memory_mb`).

## 🗃️ Ohliadnutie za rokom (1.9.8)
- **Osobný spis vášho PC:** tlačidlo *Ohliadnutie za rokom* na stránke štatistiky otvorí spis s piatimi stránkami: Dochádzka, Zmeny, Služby, Vyznamenania, Posudok. Každú stránku si môžete uložiť ako obrázok.
- **Len to, čo je doložené:** počíta zaznamenané behy a časy odomknutia zo Steamu, nič neodhaduje a povie, od ktorého dňa údaje existujú. Pri prvom spustení prečíta staršie behy z vlastného protokolu programu. Pri viacerých účtoch Steam to vynechá, lebo protokol neuvádza, čí beh to bol.
- **Zapisujú ho oba programy:** ktorá hra kedy bežala a kedy bol prevzatý bezplatný balík, sa teraz natrvalo uchováva v jednom malom súbore na rok v priečinku s údajmi (`play_history_2026.json`). Zostáva na vašom počítači.
- **Šesť možností:** napríklad počet hier v zozname, skrytie názvov hier alebo obyčajné vety namiesto žmurknutia.

**Steam Replay (2.6.8)**

- **Šiesta stránka „Steam Replay“:** ohliadnutie za rokom teraz ukazuje aj to, čo napočítal samotný Steam: hodiny, hry, achievementy, dni za sebou, hodiny za mesiac a najhranejšie hry, vedľa toho, čo zaznamenala aplikácia.
- **Nič nie je odhadnuté:** Steam počíta od 1. januára do 14. decembra na všetkých vašich zariadeniach, aplikácia len to, čo spustila na tomto PC. Stránka to aj hovorí. Ak Steam čísla nedá, povie vám prečo a tlačidlo otvorí Replay na stránke samotného Steamu.
- **Úprimná poznámka:** čítanie bolo vyskúšané na skutočných verejných Replay. Súkromný Replay potrebuje vaše prihlásenie do Steamu alebo kľúč Web API; to bolo zatiaľ vyskúšané len so simulovaným Steamom.

## 🏆 Vitrína trofejí s vašimi najvzácnejšími achievementmi (3.4.3)

- **Najvzácnejšie ako prvé:** Steam ukazuje, aký vzácny je achievement, len hru po hre. „Vitrína trofejí“ dá odomknuté achievementy celej vašej knižnice do jedného zoznamu, s podielom hráčov, ktorí ich majú.
- **Body:** čím vzácnejší, tým viac: 1 bod za to, čo má každý, 100 bodov pri 1 %, 1000 bodov pri 0,1 % a menej. Vidíte aj, koľko ich máte do 1 %, 5 %, 10 %, 25 % a 100 %.
- **Tri zoznamy:** achievementy, hry s ich bodmi a najvzácnejším kúskom a čo pribudlo naposledy. Dá sa v nich hľadať a uložiť ich ako tabuľku CSV.
- **Ak chcete, bez pomoci tohto programu:** prepínač „Len hry bez pomoci tohto programu“ vynechá každú hru, v ktorej bežal režim achievementov. Čo zostane, to ste si naozaj zaslúžili.
- **Ak chcete, správa o vzácnom:** zvolíte, od koľkých percent a či pri všetkých hrách alebo len pri tých bez pomoci. Vypnuté, kým to nezapnete.
- **Aj v Androide a v iPhone:** stránka „Vitrína trofejí“ v knižnici ukazuje rovnaké zoznamy aj prepínač. Telefón si z toho nič neukladá.
- Otvoríte ju tlačidlom „Vitrína trofejí“ na stránke „Štatistiky“. Potrebuje váš kľúč Web API a „Podrobnosti o hrách“ musia byť na Steame verejné. Veľkej knižnice sa pýtame po kúskoch s pauzami; neskôr už len hier s novými achievementmi. Jednotlivé hry a tie s tisíckami achievementov sa dajú vynechať.

## 📚 Odpracujte si svoju hromadu hanby (3.4.4)

- **Čo ešte čaká:** „Hromada hanby“ triedi celú vašu knižnicu do týchto skupín: Nikdy nedotknuté, Rozohrané, Ponechané ležať, Dokončené, Zvládnuté, Vzdané, Nikdy nekončí.
- **Počíta sa len to, čo ste naozaj hrali:** idlovanie sa odpočíta a achievementy odomknuté týmto programom sa nerátajú. Hra so 100 %, ktorú nikto nikdy nehral, zostáva na hromade.
- **Čo dohrať ako ďalšie:** hry v poradí, aké si zvolíte, každá so zostávajúcim časom. Vidíte aj, koľko hodín zaberie celá hromada a kedy bude vaším vlastným tempom preč.
- **Platí vaše slovo:** stav a čas prejdenia hry môžete nastaviť ručne, jednotlivé hry vynechať a zoznamy uložiť ako tabuľku CSV.
- **Správy, len ak chcete:** keď dokončíte hru a raz za týždeň alebo mesiac, ako je na tom hromada. Oboje je vypnuté, kým to nezapnete.
- **Aj v Androide a v iPhone:** stránka „Hromada hanby“ v knižnici ukazuje rovnaké zoznamy. Telefón, ktorý smie ovládať, vie nastaviť aj stav hry. Telefón si z toho nič neukladá.
- Otvoríte ju tlačidlom „Hromada hanby“ na stránke „Štatistiky“. Steamu sa kvôli tomu na nič nepýtame. Časy prejdenia pochádzajú z IGDB s vaším vlastným bezplatným kľúčom alebo od vás; aj bez nich ukáže, čoho ste sa nikdy nedotkli.

## 📥 Sťahovania Steamu na jeden pohľad (3.4.6)

- **Čo sa sťahuje, čo čaká a prečo:** „Sťahovanie v Steame“ ukazuje každú hru, ktorá nie je aktuálna, s tým, ako je ďaleko, rýchlosťou a zostávajúcim časom, a vedie zoznam dokončených.
- **Idlovanie už neblokuje vaše aktualizácie:** pokiaľ to v Steame nepovolíte, nesťahuje, kým beží hra, a pre Steam je idlovaná hra bežiacou hrou. S „Idlovanie uvoľňuje miesto sťahovaniu“ sa herný čas, achievementy a zberateľské karty pozastavia, kým sa všetko nestiahne, a potom samy pokračujú. Vypnuté, kým to nezapnete; tlačidlo „Uvoľniť miesto teraz“ to urobí raz.
- **PC kvôli tomu zostane hore:** nezaspí, kým Steam neskončí. Čo bude potom, určíte v časti „Spánok PC“; ak chcete, môže ho vypnúť aj samotné sťahovanie.
- **Správy, len ak chcete:** pri každej dokončenej hre alebo raz, keď je tu všetko, a keď Steam nejaké sťahovanie zadržiava.
- **Aj v Androide a v iPhone:** stránka „Sťahovanie v Steame“ v knižnici ukazuje to isté. Telefón, ktorý smie ovládať, vie nechať idlovanie uvoľniť miesto alebo pokračovať. Telefón si z toho nič neukladá.
- Otvoríte ho tlačidlom „Sťahovanie v Steame“ na stránke „Štatistiky“. Súbory Steamu sa len čítajú, jeho nastavenia sa nikdy nemenia a online sa Steamu na nič nepýtame. Ako presne to sleduje, závisí od toho, ako často Steam tie súbory zapisuje.

## 🪦 Pozrite sa, ktoré z vašich hier sa už nedajú kúpiť (3.4.7)

- **Čo zmizlo z obchodu:** „Už sa nepredávajú“ uvádza hry vo vašej knižnici, ktoré už Steam nepredáva, v troch skupinách: Už sa nepredáva, Stránka v obchode zmizla, Nie vo vašej krajine. Hry vám zostanú a môžete ich hrať ďalej.
- **Odkedy:** Steam nehovorí, kedy hra zmizla. Program sa preto raz denne sám pozrie a zapíše si deň. Pri všetkom, čo bolo preč už pred prvým pohľadom, zoznam píše „pred“ tým dňom.
- **Žiadny falošný poplach:** hra sa počíta, až keď chýba aj pri druhom pohľade o 12 hodín neskôr. Ak obchod tvrdí, že naraz zmizla väčšina vašich hier, nezapíše sa nič.
- **Správy, len ak chcete:** keď hra zmizne, alebo aj keď sa niektorá vráti. Strážiť sa dá aj váš zoznam želaní, lebo čo zmizne tam, na Steame už nekúpite. Oboje je vypnuté, kým to nezapnete.
- **Aj v Androide a v iPhone:** stránka „Už sa nepredávajú“ v knižnici ukazuje rovnaký zoznam. Telefón si z neho nič neukladá.
- Otvoríte ho tlačidlom „Už sa nepredávajú“ na stránke „Štatistiky“. Stačí jedna otázka pre Steam na každých 200 hier, bez kľúča aj prihlásenia. Demá, skúšobné verzie a nástroje sa vynechajú, pokiaľ ich nechcete vidieť. Zoznam sa dá uložiť ako tabuľka CSV.

## 🧩 Pozrite sa, ktoré DLC vašim hrám chýbajú a koľko stoja (3.4.9)

- **Čo chýba:** „DLC vašich hier“ uvádzajú DLC vašich hier, ktoré na vašom účte nie sú, s dnešnou cenou, zľavou a dňom, keď výpredaj končí. Prepínať môžete medzi: Všetky chýbajúce, V zľave, Zadarmo, Nové, Hry.
- **Aká úplná je každá hra:** pri hrách vidíte, koľko ich DLC máte a koľko stoja chýbajúce spolu, dnes aj bez zliav.
- **Neháda:** čo vlastníte, je v zozname licencií Steamu na tomto PC. Ak chýba, stránka to povie, namiesto toho, aby všetko označila za chýbajúce.
- **Správy, len ak chcete:** keď k niektorej z vašich hier vyjde nové DLC alebo keď je niektoré v zľave, od zľavy a do ceny, ktorú si zvolíte. Každá ponuka sa povie raz. Vypnuté, kým to nezapnete.
- **Aj v Androide a v iPhone:** stránka „DLC vašich hier“ v knižnici ukazuje rovnaké zoznamy. Telefón si z toho nič neukladá.
- Otvoríte ich tlačidlom „DLC vašich hier“ na stránke „Štatistiky“. Stačí jedna otázka pre Steam na každých 200 hier a každých 200 DLC, bez kľúča aj prihlásenia. Program nikdy nič nekupuje: dvojklik len otvorí stránku v obchode. Zoznamy sa dajú uložiť ako tabuľka CSV.

## 🚀 Pozrite si, zmeňte a vráťte možnosti spustenia všetkých svojich hier (3.5.0)

- **Všetko v jednom zozname:** Steam skrýva možnosti spustenia, ako napríklad `-novid`, vo vlastnostiach každej jednej hry. „Možnosti spustenia“ ich ukazujú pre celú knižnicu, s hľadaním a ako tabuľka CSV.
- **Mení sa len pri zatvorenom Steame:** Steam pri ukončení zapisuje svoj súbor sám a každú zmenu by zrušil. Zmena preto počká a zapíše sa, hneď ako je Steam zatvorený. Program kvôli tomu Steam nikdy nezatvorí a najprv urobí kópiu súboru.
- **Nič sa už nestratí:** možnosti spustenia nie sú v Steam Cloude. Ak na tomto PC zmiznú, napríklad po novej inštalácii Steamu, „Vrátiť stratené“ ich dá späť. Program si zapisuje každú zmenu s jej dňom.
- **Mnoho hier naraz:** vyberte viac hier a niečo pridajte, odoberte alebo použite vlastnú šablónu. Čo vyzerá ako preklep, sa označí: neuzavretá úvodzovka, slovo dvakrát, chýbajúce `%command%`.
- **V Androide aj v iPhone len na čítanie:** možnosť spustenia vie spustiť ktorýkoľvek program, preto ju žiadny telefón nemôže zmeniť. Heslá a kľúče v nich sa začiernia, skôr než ich PC odošle.
- Otvoríte ich tlačidlom „Možnosti spustenia“ na stránke „Štatistiky“. Steamu sa nič nepýta, všetko sa deje v jednom súbore na tomto PC.

## 👥 Koľko ľudí práve hrá vaše hry (3.5.2)

- **Pohľad do každej lobby:** „Počty hráčov“ ukazujú pre celú vašu knižnicu, koľko ľudí má práve spustenú ktorú hru, s hľadaním, filtrom a ako tabuľka CSV.
- **Od preplnených po opustené:** každá hra povie, aká je živá. Hry bez jedinej duše sú označené, rovnako tie, v ktorých je celou komunitou vaše idlujúce PC. Ak Steam hru nepočíta, povie to, namiesto toho, aby ukázal nulu.
- **Čo je obvyklé:** Steam vždy povie len súčasné číslo. Program si preto zapíše najlepšie číslo každého dňa a po troch dňoch ukazuje, či hrá viac alebo menej ľudí než zvyčajne, a najvyššie číslo, aké kedy videl.
- **Keď sa hra prebudí alebo zaspí:** ak chcete, dostanete správu, na PC, v telefóne alebo na Discorde. Počíta sa, len ak to o pár hodín povie aj druhý pohľad, lebo o štvrtej ráno je ticho v každej hre. Vypnuté, kým to nezapnete.
- **V Androide aj v iPhone:** rovnaký zoznam s hľadaním a filtrom, aj v deme. Skryté hry zostávajú mimo.
- Otvoríte ich tlačidlom „Počty hráčov“ na stránke „Štatistiky“. Netreba kľúč ani prihlásenie. Steam na jednu otázku odpovie pri jednej hre, preto sa veľkej knižnice pýtame po malých porciách rozložených na celý deň; ako často a ako rýchlo, je na vás.

## ☁️ Pozrite si uložené hry vo svojom Steam Cloude a skopírujte ich do PC (3.5.3)

- **Pohľad do cloudu:** „Uložené hry v Steam Cloude“ ukazujú, pri ktorých hrách má Steam vaše súbory, koľko a aké veľké, aj pri hrách, ktoré nie sú nainštalované. S hľadaním, filtrom a ako tabuľka CSV a ku každej hre zoznam jej súborov.
- **Kópie doma:** jedno tlačidlo dá kópie do priečinka na vašom PC, každú hru zvlášť. Potom sa načítavajú len nové a zmenené súbory. Ak chcete, program to robí sám; kým to nezapnete, je to vypnuté.
- **Staršie verzie zostávajú:** keď sa uložená hra zmení, predchádzajúce kópie sa ponechajú, predvolene tri z každého súboru. Čo zmizne z cloudu, zostane na vašom PC.
- **Len číta:** v cloude sa nič nemení, nemaže ani nenahráva. Ak je disk príliš plný, kopírovanie sa včas zastaví a povie vám to.
- **V Androide aj v iPhone:** rovnaký zoznam s hľadaním a filtrom, aj v deme, a tlačidlo, ktorým PC skopíruje jednu hru alebo všetky. Kópie vždy pristanú na PC a telefón nevidí názvy súborov.
- Otvoríte ich tlačidlom „Uložené hry v Steam Cloude“ na stránke „Štatistiky“. Používa webové prihlásenie, ktoré už máte nastavené pre bezplatné balíky. Pozretie stojí jednu otázku pre Steam; kopírovanie jednu ďalšiu za každú hru s niečím novým.

## 📌 Vlastné poznámky, hodnotenia a stavy pre každú hru (3.5.5)

- **Kde som to zostal?** „Poznámky o hrách“ držia poznámku ku každej hre: kde ste skončili, čo príde ďalej, ktoré dvere už nikdy neotvárať. S hľadaním v názvoch aj textoch, filtrami, pripnutými hrami hore a ako tabuľka CSV.
- **Vaše hodnotenie, váš verdikt:** päť hviezd s polovicami, 1 až 10 alebo 1 až 100; stupnicu môžete kedykoľvek zmeniť a nič sa nestratí. Na tom istom mieste poviete, či je hra dokončená, odložená alebo zahodená, a „Hromada hanby“ to hneď vie. Zoznam ukáže, čo ste dohrali, ale nikdy neohodnotili.
- **Pripomienka v správnej chvíli:** ak chcete, poznámka sa objaví pri spustení hry a na konci sa vás program opýta, kde ste skončili. Idlované hry sa nepočítajú. Vypnuté, kým to nezapnete.
- **Súkromné:** poznámky zostávajú v priečinku programu. Steam ich nikdy nevidí, nezapisujú sa do protokolu a správy do telefónu hovoria len to, že poznámka existuje, nie čo v nej je.
- **V Androide aj v iPhone:** čítať, písať, hodnotiť a pripínať z gauča, aj v deme. Ak sa poznámka medzitým zmenila na PC, nič sa neprepíše; dozviete sa to. Telefón si neukladá žiadnu kópiu a vy určíte, ktoré telefóny smú poznámky vidieť.
- Otvoríte ich tlačidlom „Poznámky o hrách“ na stránke „Štatistiky“ alebo cez „Poznámka a hodnotenie“ v ponuke hry. Pripomienky musia vedieť, ktorá hra beží; kde to Steam neprezradí, poznámky aj tak fungujú.

## 🛍️ Vaše hry z iných obchodov v porovnaní so Steamom (3.5.6)

- **Kde čo mám?** „Hry z iných obchodov“ uvádzajú, čo máte na Epic, GOG a Amazone, prečítané z Epic Games Launcher, GOG Galaxy, Heroic a Amazon Games. Ak ste v GOG Galaxy prepojili Xbox, Ubisoft alebo iné účty, sú tam aj ich hry. S hľadaním, filtrami, vašimi hodinami a ako tabuľka CSV.
- **Nekupujte dvakrát:** zoznam označí, čo máte aj na Steame a čo je na vašom zozname želaní na Steame, hoci to už máte inde.
- **Poctivo o názvoch:** porovnáva sa podľa názvov. Ak sa líši len edícia, napríklad „Ultimate Edition“, píše sa „pravdepodobne“ a remastery zostávajú samostatnými hrami. Ak majú dve hry len rovnaký názov, porovnanie zrušíte pravým tlačidlom.
- **Ak chcete, správa:** keď máte hru dvakrát alebo keď to, čo si želáte, už máte inde. Vypnuté, kým to nezapnete.
- **V Androide aj v iPhone:** rovnaký zoznam s hľadaním a filtrami, aj v deme. Priečinky sa nikdy neposielajú, skryté hry zostávajú mimo a vy určíte, ktoré telefóny to smú vidieť.
- Otvoríte ich tlačidlom „Hry z iných obchodov“ na stránke „Štatistiky“. Čítajú sa len súbory, ktoré si launchery nechávajú na tomto PC: žiadne prihlásenie, žiadny internet a nič sa tam nemení. Launcher, ktorý nie je nainštalovaný, sa jednoducho preskočí.

## 🤝 Programy, ktoré sa spúšťajú a končia s vašimi hrami (3.5.8)

- **Vaši pomocníci idú s vami:** OBS, Discord, správca modov alebo vlastný skript sa spustia samy, keď začnete hrať, a zatvoria sa, keď dohráte. Po hre sa chvíľu počká, aby pád nestrhol všetko so sebou.
- **Každý program má vlastný plán:** pre všetky hry, všetky okrem niektorých, alebo len určité; spolu s hrou alebo po nej (hodí sa na zálohu); s oneskorením, možnosťami spustenia, vlastným priečinkom a minimalizovaný (Windows).
- **Zatvára slušne:** nechať otvorený, požiadať o zatvorenie, alebo v núdzi zatvoriť násilím. Program, ktorý bežal už predtým, sa nikdy nezatvorí.
- **Počíta sa len skutočné hranie:** hry, ktoré len idlujú, nič nespustia.
- **V Androide aj v iPhone:** vidíte, ktoré programy sú otvorené a čo sa stalo naposledy, aj v deme, a každý môžete zapnúť alebo vypnúť. Telefón nevie program pridať ani spustiť a nikdy nevidí súbor ani priečinok.
- Otvoríte ich tlačidlom „Programy pre vaše hry“ na stránke „Štatistiky“; „Spúšťať s touto hrou“ v ponuke hry priradí program rýchlo. Program, ktorý žiada práva správcu, sa nespustí; história to povie.

## 🧩 Strážte a zálohujte svoje mody z Workshopu (3.5.9)

- **Pozrite sa, čo vaše mody robia:** „Mody z Workshopu“ uvádzajú každý mod zo Steam Workshopu na tomto PC: ktorý má aktualizáciu, ktorý sa zmenil, odkedy ste naposledy hrali, a ktorý z Workshopu zmizol. S hľadaním, filtrami, veľkosťou a ako tabuľka CSV.
- **Uchovajte, čo by sa stratilo:** keď autor mod zmaže, Steam ho skôr či neskôr odstráni aj z vášho PC. Ak chcete, program predtým skopíruje vaše mody do priečinka podľa vášho výberu: všetky, len z určitých hier, alebo len tie, ktoré práve zmizli.
- **Cesta späť po zlej aktualizácii:** ponechajte až 20 starších verzií každého modu na deň, keď aktualizácia pokazí vašu uloženú hru.
- **Žiadny falošný poplach:** chýbajúci mod sa ohlási až po druhom pohľade, a ak Steam tvrdí, že naraz zmizlo viac modov, a tým všetky, ktoré máte, program mu neverí. Správy o zmiznutých modoch alebo aktualizáciách sú vypnuté, kým ich nezapnete.
- **V Androide aj v iPhone:** rovnaký zoznam s hľadaním a filtrami, aj v deme. Odtiaľ môžete spustiť nový pohľad alebo kópiu; súbory vždy zostávajú na PC a priečinky sa nikdy neposielajú.
- Otvoríte ich tlačidlom „Mody z Workshopu“ na stránke „Štatistiky“. Netreba žiadny kľúč ani prihlásenie. Program len kopíruje, čo už Steam stiahol, a v priečinkoch Steamu nič nemení.

## 📔 Denník toho, čo ste naozaj hrali (3.4.1)

- **Bez idlovania:** Steam spočíta hranie aj idlovanie dokopy, takže jeho hodiny tu veľa nehovoria. Denník si zapíše každú hru, ktorá beží bez toho, aby ju spustil tento program, s jej začiatkom aj koncom.
- **Vaše skutočné hodiny, od prvého dňa:** zoznam „Skutočné hodiny knižnice“ odpočíta od hodín Steamu idlovanie, o ktorom tento program vie, pri každej hre aj pri celej knižnici.
- **Štyri zoznamy a graf:** hry, dni, relácie a skutočné hodiny, za dnešok, 7 dní, 30 dní, rok alebo všetko, vedľa rovnakého obdobia predtým. Dá sa v nich hľadať a uložiť ich ako tabuľku CSV.
- **Vaše pravidlá:** relácie, ktoré sú príliš krátke, alebo také dlhé, že ste zabudli hru zatvoriť, sa nepočítajú; krátke prestávky patria k relácii; prehratá noc môže patriť k predchádzajúcemu večeru; jednotlivé hry zostanú mimo. Relácie môžete zmazať alebo staré nechať zabudnúť.
- **Ak chcete, správy:** pripomienka prestávky, slovo, keď dosiahnete denný limit, a súhrn každý týždeň alebo mesiac. Vypnuté, kým to nezapnete.
- **Aj v Androide a v iPhone:** stránka „Herný denník“ v knižnici ukazuje rovnaké zoznamy. Telefón si z toho nič nenecháva a nič nemôže zmazať.
- Otvoríte ho tlačidlom „Herný denník“ na stránke „Štatistiky“; možnosti sú v nastaveniach v časti „Herný denník“. Relácie sa zapisujú vo Windows a Linuxe, kým program beží. Na Macu Steam neprezradí, ktorá hra beží, takže tam fungujú len skutočné hodiny. Idlovanie z čias, keď si program ešte nerobil záznamy, nie je známe a počíta sa ako hranie.

## 👥 Porovnanie s priateľmi (3.1.2)
Váš herný čas vedľa času vašich priateľov na Steame: všetky hodiny, posledné dva týždne a každá spoločná hra. Aplikácia vidí len to, čo Steam ukazuje každému; uzavreté profily sú vedené ako súkromné. Čo prečíta, zostáva na tomto PC.

- **Tri pohľady:** „Priatelia“ uvádzajú všetkých podľa hodín, s vaším miestom a s tým, kto je hneď pred vami a za vami. „Jeden priateľ“ postaví vedľa vás jedného človeka, hru po hre. „Hra po hre“ ukazuje vaše miesto medzi všetkými priateľmi, ktorí majú tú istú hru.
- **Rovnaké pravidlo pre všetkých:** na vaše hodiny sa pýtame rovnako ako na hodiny priateľov, takže nikto nemá náskok. Kým hry bežia, vaše hodiny v zozname ďalej rastú.
- **Kde to nájdete:** tlačidlo „Porovnať s priateľmi“ na stránke *Štatistiky*. Aplikácia sa pýta na jedného priateľa po druhom, najviac raz denne, ak nechcete skôr. Jednotliví ľudia aj jednotlivé hry sa dajú vynechať.

## 🏅 Porovnanie achievementov (3.2.6)
Vaše achievementy vedľa achievementov priateľov zo Steamu: všetky spolu, priateľ po priateľovi a hra po hre, až po jednotlivý achievement. Aplikácia vidí len to, čo Steam ukazuje každému. Čo prečíta, zostáva na tomto PC; okrem toho to môžu zobraziť len vaše spárované telefóny.

- **Tri pohľady:** „Priatelia“ zoradia všetkých podľa odomknutých achievementov, hier na 100 % alebo priemerného dokončenia. „Jeden priateľ“ postaví vedľa vás jedného človeka, hru po hre, a vie ukázať len hry, v ktorých má jeden z vás viac. „Hra po hre“ ukazuje vaše miesto v každej hre a kto má najviac.
- **Až po jednotlivý achievement:** dvojklik na hru ukáže každý achievement, čo preň urobiť, aký je celosvetovo vzácny a odkedy ho každý z vás má. Čo má len priateľ, je prvé. Texty skrytých achievementov zostávajú skryté, pokiaľ ich nechcete vidieť.
- **Šetrné k Steamu:** jedna otázka pokryje až 100 hier a neskôr sa pýta znova len na hry s novým herným časom, najskôr každé tri dni, ak nechcete skôr. Pauza, počet priateľov a vek sa dajú nastaviť.
- **Kde to nájdete:** tlačidlo „Porovnať achievementy“ na stránke *Štatistiky*. Priatelia a hry, ktoré ste vynechali z porovnania hodín, sú vynechaní aj tu.
- **Aj v Androide a v iPhone:** „Porovnať achievementy“ na stránke štatistík v aplikácii a na stránke každej hry: rebríček, jeden priateľ a každý achievement hry s dátumom. Ktoré telefóny to smú vidieť (`remote_friend_achievements`), určíte na PC: ako pri hodinách všetky, tie s „Ovládaním“, len telefóny správcu alebo žiadny. Cestou je to šifrované a telefón si z toho nič neukladá.

## 🎲 Herný večer s vašimi priateľmi zo Steamu (3.6.7)

- **Čo si dnes večer môžeme zahrať všetci?** Zaškrtnite, kto je v partii, a „Herný večer“ ukáže hry pre viac hráčov celej skupiny: kto ich má, koľko hodín máte spolu, recenzie a cenu. Skupinu uložte a nabudúce stačí jedno kliknutie.
- **Nielen to, čo má každý:** hry s Remote Play Together potrebujú pre všetkých jediný exemplár. Uvádzajú sa aj bezplatné hry a hry, ktoré chýbajú len jednému z vás, s tým, komu chýbajú a koľko stoja. Program nikdy nič nekupuje.
- **Na mieru vášho večera:** online, v kooperácii, proti sebe, na jednom gauči alebo v miestnej sieti; nové pre každého alebo známe všetkým; podľa hodín, recenzií, názvu alebo ceny. Ak sa stále neviete dohodnúť, rozhodne los a zoznam pôjde do vášho četu ako text.
- **Nikto sa nehádže do jedného vreca:** kto svoje hry na Steame skrýva, je uvedený, ale nepočíta sa. Obchodu sa pýtame na hry, nikdy na ľudí. Steam nehovorí, koľko ľudí sa do hry zmestí, takže sa pozrite na stránku v obchode, skôr než si ju všetci nainštalujete.
- **V Androide aj v iPhone:** rovnaké skupiny, filtre aj los, tiež v deme. Ktoré telefóny to smú vidieť (`remote_night`), určíte na PC: ako pri hodinách všetky, tie s „Ovládaním“, len telefóny správcu alebo žiadny. Mená putujú šifrovane a telefón si z toho nič neukladá.
- Otvoríte ho tlačidlom „Herný večer“ na stránke „Štatistiky“. Používa váš bezplatný kľúč Steam Web API. Ľudia a hry, ktoré ste vynechali z porovnania s priateľmi, zostávajú vonku aj tu.

## 🔎 Hľadanie v obchode (1.4.9)
Vlastná hlavná karta za **📊 Štatistiky**: prehľadáva celý uložený katalóg Steamu (~200 000 aplikácií) aj bez internetu. Filtrujte podľa typu, ceny, zľavy, achievementov, hodnotenia, dátumu vydania, platforiem, Steam Decku, značiek, kategórií, vývojára a vydavateľa – alebo napíšte hľadaný riadok ako `trophies>=5000 price<=2`. **Skrytie vlastnených hier** je predvolene zapnuté. Predvoľby: *5000+ achievementov*, *najlacnejšie hry pre počet hier* (skutočné platené hry, žiadne free-to-play, zoradené podľa ceny), *dobre hodnotené a lacné* a ďalšie; uložte si aj vlastné. Stĺpce, zoradenie a limit výsledkov sú v možnostiach zobrazenia; export do CSV. Pri prvom použití katalóg raz načíta ďalšie polia (asi 25 minút na pozadí).

**V hľadaní v obchode (1.9.0):** dva nové stĺpce, *Čas prejdenia* a *ProtonDB* (ako dobre hra beží v Linuxe a na Steam Decku). Oba sa dajú zoradiť, filtrovať vo formulári aj napísať do hľadaného riadka, napríklad `deck:verified beat<=10` alebo `proton:gold`. Tlačidlo *Načítať časy prejdenia a ProtonDB* sa spýta na hry aktuálneho hľadania.

- **Balíky vedľa hier v hľadaní v obchode:** každý bundle a balík na Steame (asi 49 500) s počtom hier, koľko z nich je pre vás nových, a cenou za novú hru. Hotové hľadania ako *Najlacnejšie na hru* alebo *Všetko do 1 €*, vrátane filtrov a zoradenia. Prvé načítanie trvá asi desať minút, potom je zoznam hneď tu. (2.1.1)
- **Označiť a pozbierať:** zaškrtnite hry a balíky v oboch zoznamoch, napríklad všetky za 49 centov, a *Vložiť do košíka* ich vloží do vášho košíka na Steame naraz. Predtým uvidíte zoznam s dnešnými cenami. Čo máte, čo už je v košíku alebo v označenom balíku, sa vynechá.
- **Program nikdy neplatí:** len plní košík. Nákup dokončíte sami na stránke Steamu.
- **Úprimná poznámka:** načítanie balíkov a cien bolo vyskúšané so skutočným Steamom. Plnenie košíka prihláseného účtu zatiaľ len so simulovaným Steamom.

- **Katalóg balíkov:** možnosti vyrovnávacej pamäte majú pod katalógom Steamu nový blok. *Uložiť celý katalóg balíkov do vyrovnávacej pamäte* sa opýta Steamu na každé existujúce číslo balíka a odpovede si nechá v `steam_cache.db`: názov, cenu, obsah a zľavu všetkého v obchode, k tomu to, čo Steam prezradí o balíkoch mimo obchodu. O mnohých z nich Steam povie len to, že existujú. (2.1.9)
- **Vaším tempom:** spúšťate, pozastavujete a obnovujete ho oddelene od všetkého ostatného. Prvý prechod trvá asi päť až šesť hodín; po pauze alebo reštarte pokračuje na tom istom mieste. Je vypnutý, kým ho nezapnete, a vy zvolíte, koľko sa načíta.
- **Zostáva čerstvý sám:** na balíky, ktoré uvádza zoznam zmien Steamu, sa pýta znova do pár minút. K tomu prídu krátke prechody podľa pravidla v tabuľke vyrovnávacej pamäte a jeden úplný každých 30 dní. Obnovenie nikdy nič nemaže.
- **Vrátane hľadania balíkov:** kým je katalóg zapnutý, hľadanie balíkov používa jeho zoznam a vlastný už nenačítava.

## 🔎 Hľadanie v každom stĺpci (0.5.9)
Každá tabuľka má vyhľadávacie pole pre každý stĺpec: text, `!word` (bez), `>20`, `<5`, `5..10`, `a | b` (alebo).

## Novinky na Discord, Telegram a ďalšie (2.6.0)

Všetko je vypnuté, kým to nezapnete, a používate vlastné účty; medzi tým nie je žiadna spoločná služba. Discord a Telegram môžu čítať, čo sa tam posiela. Adresy a tokeny sú uložené zašifrované a v protokole sa nikdy neobjavia.

- **Štyri ďalšie miesta pre novinky:** Discord, Telegram, Home Assistant a ľubovoľný vlastný webhook (n8n, Node-RED, Slack …). Dokončené hry, zastavenia, bezplatné balíky, udalosti Steam, výpadky internetu aj ranná správa idú tam, aj bez telefónu.
- **Každý používa vlastný prístup:** medzi tým nie je žiadna spoločná služba a všetko je vypnuté, kým to nezapnete. Adresy a tokeny sú uložené šifrovane a v protokole začiernené.
- **Každé miesto má vlastné pravidlá:** ktoré správy, s názvami hier alebo bez nich, potichu alebo nie. Tiché hodiny, zbieranie a denný limit platia pre všetky. Home Assistant a vaša vlastná adresa môžu dostávať aj pravidelný znak života.
- **Najprv vyskúšať, potom veriť:** každé miesto má skúšobné tlačidlo a zrozumiteľne povie, čo je zle. Rozhovor v Telegrame sa nájde stlačením tlačidla. Ak jedna služba visí, ostatné aj hry idú ďalej.

### Discord

1. V Discorde: pravé tlačidlo na kanáli → Upraviť kanál → Integrácie → Webhooky → Nový webhook.
2. Skopírujte URL webhooku a vložte ju vyššie.
3. Pošlite skúšobnú správu, potom to zapnite.

### Telegram

1. V Telegrame napíšte /newbot používateľovi @BotFather, vyberte názov a vložte token vyššie.
2. Otvorte svojho nového bota, ťuknite na Start a napíšte mu čokoľvek.
3. Stlačte „Nájsť môj chat“, pošlite skúšobnú správu, potom to zapnite.

### Home Assistant

1. V Home Assistante otvorte svoj profil → Zabezpečenie → vytvorte dlhodobý prístupový token a vložte ho vyššie. Cesta „webhook“ token nepotrebuje, len ID spúšťača webhooku.
2. Pošlite skúšobnú správu, potom to zapnite.
Ako udalosť (steam_idle_message) alebo webhook: vaše automatizácie môžu reagovať na druh, nadpis a text.

### Vlastná adresa (webhook)

Na všetko ostatné, čo prijíma webhook, napríklad n8n, Node-RED, Slack, Mattermost alebo vlastný skript. Mimo vašej domácej siete musí adresa začínať na https.

## 🌐 Rozšírenie prehliadača, ktoré na stránkach Steamu ukazuje, ako ďaleko tu hra je (2.7.8)

- **Pole na stránke hry:** v obchode, v komunite aj pri zberateľských kartách vidíte hodiny, cieľ, achievementy a či hra beží. Jedno kliknutie ju spustí alebo zastaví. Ak je vo vašom zozname bezplatných, pole to povie.
- **Malé značky na obrázkoch:** v hľadaní, v zoznamoch aj na úvodnej stránke nesie každá hra z vašej knižnice svoje hodiny. ▶ = beží, ✓ = cieľ dosiahnutý.
- **Cena a najnižšia cena (3.2.3):** na stránke hry v obchode, ktorú ešte nemáte, pole ukazuje dnešnú cenu, najnižšiu cenu v histórii s jej dňom a aký je medzi nimi rozdiel. Pri najnižšej cene zozelenie. Potrebuje to váš vlastný bezplatný kľúč IsThereAnyDeal v nastaveniach cien programu.
- **Bez kľúča:** pole ukazuje najnižšiu cenu, ktorú videl sám program, a odkedy sa pozerá. Netvrdí, že bola najnižšia v histórii.
- **Dá sa nastaviť:** vypnite to v programe alebo v rozšírení, ukazujte to aj pri hrách, ktoré máte, a zvoľte, ako blízko k najnižšej cene pole zozelenie.
- **Akú hodnotu majú veci (3.6.4):** v hľadaní na trhu a vo vašom inventári ukazuje malý štítok na každom predmete, koľko by ste zaň po poplatkoch dostali a koľko kusov máte. Hodnoty pochádzajú z toho, čo program už vie, takže plná stránka nestojí Steam ani jednu otázku. „≈“ označuje približnú hodnotu zo zoznamu celého trhu.
- **Predmet, ktorého stránka je otvorená:** cena, čo dostanete po poplatkoch, koľko ich vlastníte, zmena za 30 dní a za rok, rozpätie posledného roka a predaje za posledných 24 hodín.
- **Váš inventár:** stránka inventára ukazuje, koľko máte predmetov a koľko vynesú po poplatkoch.
- **Odznaky:** na stránke odznaku kliknutie zistí, koľko stoja chýbajúce karty pre ďalšiu a pre najvyššiu úroveň. Ďalšie tlačidlo otvorí nákupnú stránku samotného Steamu s týmito kartami.
- **Len pozerá:** rozšírenie nikdy nič nekupuje, nepredáva ani nepotvrdzuje, to robíte na Steame vy. Každá časť sa dá vypnúť a vy zvolíte, ktorú sumu značky ukazujú a od akej sumy sa objavia.
- **Ikona v prehliadači:** ukazuje, koľko hier beží. Kliknite na ňu, uvidíte ich, jednotlivé zastavíte a herný čas spustíte alebo zastavíte.
- **Ako ho získate:** Nastavenia → Rozšírenie prehliadača → „Nastaviť rozšírenie“ ukáže tie tri kroky. Funguje v Chrome, Edge, Brave, Opere, Vivaldi aj vo Firefoxe. V obchodoch prehliadačov rozšírenie ešte nie je, preto sa načíta z priečinka; po aktualizácii programu sa obnoví samo. Firefox ho po zatvorení zabudne.
- **Súkromné:** rozpráva sa len s programom na tom istom PC, vlastným kľúčom. Nevidí heslá ani vaše prihlásenie do Steamu a nevie odomykať achievementy. Ak chcete, smie sa len pozerať.

## 🔤 Vyberte si písmo: 60 je súčasťou, vyše 1 800 ďalších na požiadanie (3.6.1)

- **Každá časť vlastné písmo:** v časti „Vzhľad“ → „Písma“ zvolíte, čím sa píše text, nadpisy, zoznamy a kód. Okno sa zmení hneď a jedno kliknutie vráti obvyklé písmo.
- **Zoznam, ktorý zvládne tisíce:** každý názov je napísaný vlastným písmom, ešte skôr než ho načítate. Hľadajte a filtrujte podľa druhu, pôvodu a sústavy písma a vyskúšajte vlastnú vetu v ľubovoľnej veľkosti.
- **Načítajte len to, čo sa vám páči:** s programom prichádza 60 rodín písma. Vyše 1 800 bezplatných z Google Fonts sa dá načítať po jednej cez „Načítať“, vždy skontrolované a s licenciou.
- **Vlastná zbierka:** cez „Vlastné priečinky“ ukážete programu svoje priečinky s písmami. Len sa čítajú, nič sa v nich nemení ani nekopíruje.
- **Žiadne prázdne štvorčeky:** čo písmo napísať nevie, napríklad arabčinu, hindčinu alebo japončinu, napíše iné vhodné. Pre 19 sústav písma sú pribalené malé písma Noto, ak váš systém žiadne nemá.

## 🎲 Kocka písiem: iné písmo každých pár minút, hodín, dní, týždňov alebo mesiacov (3.6.6)

- **Prekvapenie podľa plánu:** s voľbou „Náhodne meniť písmo“ v časti „Písma“ si okno vyžrebuje nové písmo každých 20 minút, každé 3 dni alebo raz za mesiac, ako chcete. Je to vypnuté, kým to nezapnete.
- **Vaše pravidlá:** zvoľte, ktoré písma sa zúčastnia (pribalené, obľúbené, tie na tomto PC alebo všetky), ktoré druhy a či sa mení všetko, len nadpisy, alebo každá časť zvlášť. Žiadne písmo nepríde druhý raz, kým sa nevystriedajú všetky.
- **Cesta späť je vždy:** „Vrátiť moje písmo“ v ozname, v ponuke ikony vedľa hodín alebo Ctrl+Shift+F hneď vráti vaše vlastné písmo. Tieto tlačidlá sú vždy napísané obvyklým písmom, aj keď kocka vybrala hieroglyfy.
- **Neprekáža:** zúčastnia sa len písma, ktoré vedia písať vaším jazykom, z internetu sa nič nenačítava a zmena počká, kým píšete, posúvate alebo odpovedáte na otázku. Idlovanie si z toho nič nevšimne.
- **Vyskúšajte písma na vlastnom texte:** v časti „Písma“ sa váš skúšobný text dá ukázať v každom riadku zoznamu („Aj v zozname“), s hotovými ukážkami písmen a dvojníkov ako 0 a O. Najlepšie si označte hviezdičkou.
- **Vlastné stránky:** nastavenia teraz končia časťou „Písma“ a pod ňou „Jazyky“. Jazyky sa načítajú a odstránia priamo tam, bez ďalšieho okna, a nárečia dostanú vlastný zoznam.
