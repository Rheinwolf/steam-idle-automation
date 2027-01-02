# Bezplatné balíky 🎁

Steam pravidelne rozdáva hry, DLC a nástroje zadarmo („bezplatné licencie“). Program ich nájde a pridá na váš účet – ako zberateľ, ktorý prechádza obchodom a berie každú vzorku zdarma.

## Prihlásenie

Na získavanie treba prihlásenie do obchodu Steam (cookies `sessionid` + `steamLoginSecure`).

1. Karta 🎁 → **🌐 Prihlásenie do Steamu**. Otvorí sa malé okno prehliadača (Edge/Chrome/Brave).
2. Prihláste sa ako zvyčajne (aj so Steam Guard). Okno sa zatvorí samo.
3. Cookies sa ukladajú do `config.json`, na každom systéme zašifrované cez AES-256-GCM (od verzie 1.3.6; predtým ich Windows držal v Správcovi poverení), nikdy nie ako čitateľný text. *Remember me* ich na pozadí obnovuje každých 24 hodín.
4. **Od verzie 1.2.7** prihlásenie prežije aj aktualizácie a reštarty: keď sa program spustí bez cookies, prečíta ich na pozadí z miniprehliadača (ten si drží vlastné prihlásenie do Steamu). Zatvorenie prihlasovacieho okna sa počíta ako *zrušené*.
5. **Obnovené včas:** až tri hodiny pred vypršaním prihlásenia do Steamu si program na pozadí vyzdvihne čerstvé, bez prerušenia bezplatných balíkov. Na to pri prihlásení raz zaškrtnite *Remember me*. Malé okno prehliadača sa teraz riadne zatvorí, takže sa prihlásenie naozaj uchová. **Čakajú len bezplatné balíky:** ak sa predsa musíte prihlásiť znova, herný čas a achievementy bežia ďalej. Po prihlásení pokračujú bezplatné balíky tým istým balíkom. Žiadna správa už nezdržuje celý program. (2.0.0)

## Hľadanie a filtre

- Typy: hry, demá (predvolene vypnuté), DLC, softvér, soundtracky, mody.
- Len s achievementmi (zapnuté), len so zberateľskými kartami, hľadaný výraz.
- **Len darované hry** (`free_only_promos`): len časovo obmedzené ponuky −100 %, žiadne free-to-play.
- **Len zo zoznamu želaní**, preskočiť ignorované aplikácie, preskočiť to, čo vlastníte.
- Vložte zoznam SubID zo **SteamDB**.

### Jemný filter pre bezplatné balíky (1.5.1)

- **Filter podľa hodnotenia, značiek a jazyka:** bezplatné balíky sa dajú zúžiť podľa najmenšieho hodnotenia (podiel kladných recenzií, najmenší počet recenzií), žiadaných a nežiadaných značiek a jazykov, ak chcete, len s plným dabingom. Pri DLC a demách bez vlastných recenzií platí hodnotenie základnej hry. Nič sa nezahodí: uvoľnite filter a tituly sú hneď späť.
- **Playtesty sú samostatný typ:** predvolene vypnutý. K otvoreným playtestom sa pripojí rovno, o uzavreté len požiada, ak to povolíte. Do limitu aktivácií Steamu sa nepočítajú.
- **Preberanie má pauzu, kým hráte:** keď beží hra, ktorú nespustil program, preberanie počká a pokračuje, keď ju zatvoríte, ak chcete, až o pár minút neskôr. Predvolene zapnuté.
- **Po aktualizácii:** katalóg sa raz opýta Steamu na jazyky všetkých titulov (asi 25 minút na pozadí). Všetky možnosti sú v `config.json` (`free_*`).

### Nové bezplatné balíky naživo zo Steamu (1.8.4)

- **Minúty namiesto ďalšieho hľadania:** Steam vedie verejný zoznam všetkého, čo sa v jeho obchode mení. Program ho teraz číta každých päť minút a nový bezplatný balík ide v bezplatných balíkoch na začiatok fronty, pred tisíce tých, čo už čakajú. Doteraz sa objavil, až keď sa celý zoznam prehľadal znova.
- **Bez prihlásenia:** zoznam sa číta anonymne, bez vášho účtu, mena a hesla. Prihlásenie do Steamu potrebuje ako doteraz len preberanie.
- **Zadarmo, ale ešte nevyšlo:** takéto balíky sa zapamätajú a pridajú, keď vyjdú. Čo sa zmeškalo, kým bol program zatvorený, sa pri ďalšom spustení dobehne.
- **Aj katalóg Steamu zostáva čerstvý:** ten istý zoznam uvádza každú hru, DLC a demo, ktoré sa práve zmenili. So zapnutým katalógom Steamu ich program vyhľadá v obchode a odpovede zapíše rovno do vyrovnávacej pamäte: cenu, zľavu, dátum vydania, recenzie, nové tituly. Bežná aktualizácia katalógu zostáva zapnutá pre to, čo zoznam Steamu už nepokrýva.
- **Rozhodujete vy:** deväť možností v novom poli *Naživo zo Steamu* v bezplatných balíkoch: ako často, čo ide dopredu, čo sa hlási, či sa nálezy preberú hneď, aj keď bezplatné balíky nebežia (predvolene vypnuté), a ako dlho sa všetko pamätá.

### Každá hra si privedie svoje bezplatné DLC (2.4.6)

- **Najprv hra, DLC hneď za ňou:** pri každom pridaní hry sa program opýta Steamu, ktoré z jej DLC sú zadarmo, a zaradí ich ako ďalšie. Základná hra tam teda už je a „treba základnú hru“ sa im už nestane.
- **Hry, ktoré už máte:** prejdú sa na pozadí a znova po 14 dňoch. Čo sa nájde, je v zozname aj s počtom achievementov. Čo stojí peniaze, vypadne.
- **Zadarmo, ale len cez Steam:** niektoré bezplatné DLC nemajú balík na webe, takže ich vie pridať len samotný Steam. Zoznam ich drží v časti *Preskočené*, pravé tlačidlo ich otvorí v Steame a na želanie to program urobí sám.
- **Vaša voľba:** deväť možností v novom poli *Bezplatné DLC vašich hier*: ktoré hry, čo pôjde dopredu, čo sa pridá bez *Spustiť*, správy a ako často sa pozrieť znova.

### „19 ešte nenačítaných“, hoci tam bolo všetko (2.4.7)

- **Správne spočítané:** balíky zo živého prúdu a bezplatné DLC boli v zozname, ale nie v počte *načítaných*. Stránka tak pýtala balíky, ktoré žiadne kliknutie nevedelo načítať. Teraz sa počíta všetko v zozname a niečo chýba len vtedy, keď hľadanie naozaj nie je dokončené.
- ***Načítať VŠETKO* odpovedá:** kým sa balíky pridávali alebo program čakal na Steam, kliknutie neukázalo vôbec nič. Teraz výsledok povie krátka správa.

### Okno stálo, hoci pracovalo len pozadie (2.5.3)

- **Bezplatné balíky:** stránka stále dookola čítala dlhý zoznam balíkov Steamu priamo v okne. Teraz sa to deje na pozadí a len vtedy, keď Steam zoznam zmenil.
- **Inventár a štatistika:** ceny po odpočítaní poplatkov sa počítajú raz na cenu namiesto raz na riadok. Štatistika sa počíta popri okne.
- **Pri aktualizácii sa nestratí žiadna hra:** ak Windows alebo čistiaci nástroj vyprázdnil dočasný priečinok, jednotlivé hry sa nedali odovzdať novej verzii. Priečinok sa teraz jednoducho vytvorí znova.
- **Protokol pomenuje vinníka:** ak okno neodpovedá dlhšie než 1,5 sekundy, protokol zapíše aj to, ktorá iná časť programu práve pracovala.

## Kontroly pred získaním (0.6.2)

Program sa Steamu opýta, čo už vlastníte a čo je vo vašom zozname želaní a zozname ignorovaných, a preskočí balíky, ktoré by Steam aj tak odmietol (DLC bez základnej hry, bez stránky v obchode). Šetrí to čas aj aktivácie.

**DLC, soundtracky a mody (0.9.2):** základná hra pochádza z údajov obchodu Steam alebo pri komunitných modoch zo stránky v obchode. Steam taký balík bez základnej hry odmietne prázdnym HTTP 500; program potom skontroluje obchod, balík natrvalo preskočí (*treba základnú hru …*) a nepovažuje to za znak čakania.

**Z katalógu** (1.2.0): so zapnutým *Uložiť celý katalóg Steamu do vyrovnávacej pamäte* sa základná hra a kontrola platené/bezplatné berú najprv z katalógu a do zoznamu sa pridajú bezplatné aplikácie z katalógu, ktoré ešte nevlastníte (0 € s balíkom, free to play).

**Bezplatné balíky: bezplatné základné hry, platené hry, tlačidlo nového pokusu (0.9.3):**

- **Najprv bezplatná základná hra:** keď DLC potrebuje základnú hru, ktorá je sama zadarmo (bezplatné hranie alebo darovaná s -100 %), program pridá najprv ju a potom DLC, namiesto toho, aby DLC preskočil natrvalo. Niektoré hry zadarmo (napr. *Simutrans*) sa dajú pridať len v klientovi Steam – vtedy to DLC povie a pravé tlačidlo › *Pridať základnú hru v Steame (klient)* otvorí inštalačné okno Steamu (stačí ho zatvoriť, hra vám v knižnici zostane).
- **Preskočené sa vracajú samy:** DLC, ktoré čakajú na základnú hru, sa vrátia do *Otvorené*, len čo základnú hru máte.
- **Platené hry sa už neskúšajú:** „bezplatné“ hľadanie Steamu uvádza aj hry s bezplatným víkendom alebo skúšobnou verziou (napr. *Battlefield 6* za 17,49 €). Teraz sa preskočia ako *Stojí peniaze* ešte skôr, než program hľadá licenciu.
- **Tlačidlo nového pokusu opravené:** *Skúsiť preskočené znova ▾* otvorí ponuku: všetky preskočené balíky (okrem už vlastnených a ručne preskočených) alebo jeden druh preskočenia, každý s počtom. Predtým vracalo len „odmietnuté“ balíky, takže vyzeralo, že nerobí nič. Preskočenia „Stojí peniaze“ sa po týždni preveria znova.

**Skúsiť chránené achievementy znova, skutočné načítanie bezplatných balíkov, označenie riadka (0.9.4):**

- **🔄 Načítať znova naozaj začína od nuly:** krátky dialóg sa opýta, čo vymazať: vyrovnávaciu pamäť hľadania (zoznam, celkový počet, počty achievementov), pamäť podrobností aplikácií (ceny, základné hry), automatické preskočenia (stojí peniaze, chýba základná hra, žiadny bezplatný balík …) a na želanie aj vaše ručné preskočenia. Voľba sa zapamätá. Už pridané tituly zostanú vždy. Počítadlá začnú na 0 a znova rastú, kým sa prehľadáva celý obchod. *⚡ Načítať VŠETKO* naproti tomu všetko ponechá a len pokračuje tam, kde sa posledné hľadanie zastavilo.
- **Označenie riadka zmizne:** kliknutie kamkoľvek mimo zoznamu (nad neho, na tlačidlo, do iného zoznamu) alebo na jeho prázdnu časť teraz označenie riadka zruší. Výber položky z ponuky pravého tlačidla ho ponechá.

**Počítadlá počas hľadania, okná na správnom monitore (0.9.7):**

- **Počítadlá, kým beží hľadanie:** *Načítané / spolu* ukazuje celkový počet zo Steamu so znakom *~*, kým nie je načítaná každá stránka (Steam ho len odhaduje), a *otvorené* počíta len už načítané tituly – rovnaké číslo ako karta *Otvorené*, napr. *otvorené: 10 530 · ešte nenačítané: ~13 104*. Predtým sa nenačítané tituly rátali ako otvorené (23 634 namiesto 10 530). Riadok priebehu znie *Načítané: 11 600 / ~24 704*.
- **Okná sa otvárajú na správnom monitore:** ďalšie okná (dialóg načítania, história, upratanie licencií …) a správy sa otvárajú v strede nad oknom programu, na tom istom monitore. Predtým ich Windows dával vľavo hore na hlavný monitor – pri programe na celej obrazovke druhého monitora to vyzeralo ako pád.

**Jasný dôvod namiesto „žiadne bezplatné SubID“ (0.9.8):**

- **Jasné dôvody namiesto „žiadne bezplatné SubID“:** keď stránka v obchode nemá čo pridať, zoznam teraz povie prečo: *stojí peniaze (17,49 €, −75 %)* pri hrách, ktoré sú len zľavnené alebo majú bezplatný víkend, *predbežný prístup bez možnosti kúpy – novým hráčom sa už nepredáva*, *stiahnuté z predaja*, *ešte nevyšlo (čoskoro)*, *free to play len cez klienta Steam* alebo *na stránke v obchode niet možnosti kúpy – stiahnuté alebo sa vo vašom regióne nepredáva*. Platené tituly skončia v skupine *stojí peniaze* a po týždni sa skontrolujú znova.
- Predtým preskočené položky si nechajú starý text, kým nepoužijete *Skúsiť preskočené znova*.

**Predbežný prístup, uzavreté playtesty, o limite rozhoduje Steam (1.0.0):**

- **Predbežný prístup sa teraz rozpozná:** 0.9.8 pri hre Idle Medieval Tavern stále písala „žiadne bezplatné SubID“. Dôvod: každá stránka obchodu Steam má v štýloch pravidlo, ktoré spomína nákupné pole, aj keď na stránke žiadne nie je, a kontrola ho zaň považovala. Teraz sa počíta len skutočné nákupné pole, takže zoznam povie *Predbežný prístup bez možnosti kúpy – novým hráčom sa už nepredáva*. Keď `/api/appdetails` o aplikácii nič nevie (stiahnuté hry), prečíta sa namiesto „žiadna stránka v obchode pre váš účet“ samotná stránka.
- **Uzavreté testovania:** Gridiron, NightSpawn a podobné stránky ponúkajú len *Požiadať o prístup* – zoznam teraz hovorí *uzavreté testovanie – len cez „Požiadať o prístup“ na stránke v obchode*.
- **O limite rozhoduje Steam, nie naše počítadlo:** vlastné počítadlo (asi 30 za 90 minút) limit Steamu len háda; ručné pridania a druhá aplikácia ho môžu predbehnúť (ukazovalo 32/30, hoci ručné pridávanie ešte fungovalo). Keď hlási „plné“, ďalší balík sa aj tak skúsi: ak ho Steam prijme, od tej chvíle rozhoduje Steam, kým limit nenahlási sám; až potom sa začne čakanie.

**Poradie získavania = poradie v zozname (1.0.3):**

- **Najprv to, čo je viditeľne hore:** pri *Prehľadávanie obchodu: najnovšie* a zozname zoradenom podľa achievementov sa brali najnovšie tituly (často bez známeho počtu achievementov, teda hlboko v zozname) a vrch zoznamu sa nikdy nepohol. Teraz sa balíky berú presne v poradí, ktoré zoznam ukazuje: titul navrchu sa skontroluje, pridá, opustí zoznam *Otvorené* a posunie sa ďalší.

**Prihlasovacia stránka napriek prihláseniu = limit aktivácií (1.0.5):**

- **Koniec falošného „relácia vypršala“:** asi po 30 pridaniach za pár minút Steam ďalšie posielal na svoju prihlasovaciu stránku – hoci samotné prihlásenie bolo v poriadku (kontrola zakaždým hovorila *prihlásené*). Aplikácia to považovala za vypršanú reláciu, obnovovala ju znova a znova a nakoniec si pýtala nové cookies. Teraz prihlásenie preverí: prihlásené, a predsa poslané na prihlasovaciu stránku = aktivačný limit Steamu, takže sa začne bežné čakanie a relácia zostane na pokoji.

## Limit Steamu

Steam dovoľuje asi **30 aktivácií za 90 minút** (kĺzavé okno). Program ich počíta sám (`free_window_limit` / `free_window_minutes`, nastaviteľné) a počas čakania (predvolene 91 minút) stojí, namiesto toho, aby Steam zasypával.

## Vysvetlené chyby

Každá odpoveď Steamu (všetkých 84 kódov výsledku nákupu) sa ukáže zrozumiteľnými slovami a po skupinách (limit, už vlastnené, regionálny zámok, …). **HTTP 403 s platným prihlásením** = tento balík je zablokovaný a preskočí sa. Ak je balík odmietnutý, rozhodnú náhodné iné (`free_random_checks`, predvolene 2): ak jeden prejde, odmietnutý balík sa preskočí, inak sa program pozastaví. Ručne: pravé tlačidlo › *Preskočiť* / *Skúsiť znova*.

**Bez internetu (0.8.9):** ak je Steam úplne nedostupný, nepočíta sa to ako odmietnutie. Program ukáže *Bez internetu*, počká, kým sa spojenie vráti, a potom skúsi ten istý balík znova. Výpadky tak nikdy nespustia čakanie ani automatické preskočenie.

## Len získavanie (od 1.0.5)

*Spustiť* len získava balíky. So zapnutou nekonečnou slučkou (`pipeline_loop`) sa ďalšie balíky po čakaní načítajú samy. Achievementy a herný čas sa spúšťajú osobitne na vlastných kartách; niekdajšia automatická reťaz (načítať knižnicu → achievementy → herný čas) bola v 1.0.5 odstránená.

## Strážca (0.6.9)

Každých N hodín hľadá nové darované hry (`free_watch_hours`, 0 = vypnuté) a získa ich (alebo ich len nahlási).

## Upratať bezplatné licencie (0.7.0)

Vypíše bezplatné licencie na vašom účte s typom (hra, demo, DLC, softvér) a achievementmi. Odstráňte tie, ktoré nechcete (napr. všetky demá). **Hry s achievementmi sú predvolene chránené.**

**Prečo bezplatné balíky zrazu ukazovali ~29 000 položiek namiesto ~24 700?** Do verzie 1.4.4 pridával katalóg celého Steamu asi 4 600 ohlásených, ale nevydaných hier (*Čoskoro*), ktoré Steam označuje za bezplatné. Žiadne demá nepribudli. Od verzie 1.4.5 zostávajú vo vyrovnávacej pamäti a ukážu sa až po vydaní.

## Bezplatné hry v iných obchodoch (2.6.4)

Pozrie sa, čo Epic, GOG a Prime Gaming práve darujú, a dá vám vedieť. Prihlásenie v týchto obchodoch netreba a nič sa za vás nezíska: tlačidlo otvorí stránku obchodu, zvyšok je na vás. Prime vyžaduje platené členstvo Amazon Prime a Amazon neuvádza dátum konca.

- **Jeden zoznam pre tri obchody:** *Bezplatné balíky → Epic, GOG, Prime* ukazuje, čo Epic, GOG a Prime Gaming práve rozdávajú, dokedy a čo bolo oznámené. Jedno kliknutie otvorí stránku v obchode.
- **Povie vám to včas:** nové hry zadarmo sa hlásia na PC, v telefóne a ak chcete, aj na Discorde a podobne. V časti „Rozšírené“ môžete pridať pripomienku pred koncom a oznámené hry. Čo odškrtnete, sa už nikdy nespomenie.
- **Žiadne prihlásenie, žiadne preberanie:** aplikácia len číta verejné stránky obchodov. Vyzdvihnúť si hru zostáva na vás; berte ju ako priateľa, ktorý zakričí „pizza zadarmo“, ale domov vám ju neodnesie.
- **Úprimne o Prime:** Amazon uvádza len deň, keď hra začína, nikdy nie koniec, preto zoznam píše „koniec neuvedený“. Hry Prime potrebujú platené členstvo Amazon Prime.
