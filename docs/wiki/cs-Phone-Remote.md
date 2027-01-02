# Ovládání z telefonu 📱

Ovládejte program na PC z telefonu – žádný cloud, žádný účet. Telefon mluví přímo s vaším PC.

## Dvě cesty

| | Stránka v prohlížeči | Aplikace v telefonu |
|---|---|---|
| Nainstalovat | nic – otevřít stránku, *Přidat na plochu* | `.apk` pro Android / `.ipa` pro iPhone z vydání |
| Víc PC | ne | ano |
| Upozornění na pozadí | omezeně | ano |

## Zapnout (PC)

*Nastavení → Ovládání z telefonu* (2.8.9)

**1. Zapnout**

Sledujte a ovládejte tento program z telefonu. Tři kroky a máte hotovo.

**2. Kde chcete telefon používat?**

- **Jen doma:** telefon a PC jsou ve stejné Wi-Fi. Nic dalšího se nastavovat nemusí.
- **Doma i na cestách:** doma všechno běží dál přes vaši Wi-Fi. Na cestách se přidá vaše vlastní bezplatná schránka u Cloudflare. Telefon spárujete jen jednou a mezi oběma přepíná sám.

## Spárovat (telefon)

### Jen doma

1. Telefon musí být ve stejné Wi-Fi jako toto PC.  
2. Otevřete aplikaci v telefonu, klepněte na „Přidat PC“ a naskenujte tento QR kód. Bez aplikace: naskenujte ho fotoaparátem a odkaz otevřete v prohlížeči.  
3. Když se Windows zeptá na firewall, klikněte na „Povolit přístup“.  
Děláte to jen jednou pro každý telefon.  

### Doma i na cestách

1. Otevřete aplikaci v telefonu. Je jedno, kde jste, mobilní data ani VPN nevadí.  
2. Klepněte na „Přidat PC“ a naskenujte tento QR kód.  
Jednou pro každý telefon stačí. Potom přepíná sám: doma vaše Wi-Fi, na cestách vaše schránka.  
Kód nikomu jinému neukazujte, protože telefonu otevře dveře.  

## Nainstalovat aplikaci

- **Android:** stáhněte `SteamIdleAutomation-vX.Y.Z-Android.apk`, otevřete ho a jednou povolte *Instalaci neznámých aplikací*. Aktualizace se instalují přes starou verzi.
- **iPhone:** stáhněte `…-iOS-unsigned.ipa` a nainstalujte ho přes [Sideloadly](https://sideloadly.io/) se svým bezplatným Apple ID. Apple nechá takové aplikace běžet 7 dní; Sideloadly je obnovuje, dokud běží na PC.

## Co všechno umí

Přehled s postupem a zbývajícím časem; spouštění a zastavování Herní doby, Achievementů a Free Packages; seznamy s hledáním; spouštění jednotlivých her; změna počtu her najednou; čtení protokolu; upozornění (cíl dosažen, balíčky přidány, běh dokončen). Achievementy se spustí až po potvrzení v telefonu.

**Alarm při výpadku:** když se na PC nelze dostat 30 minut (15–240, nastavuje se pro každé PC), telefon vás jednou upozorní a znovu, až bude zpátky.

## Bezpečnost

- **Ve výchozím stavu vypnuto.**
- Každý požadavek potřebuje párovací kód; 10 špatných kódů tu adresu na minutu zamkne. *Nový kód* odpojí každý telefon.
- **Šifrované (0.7.7):** HTTPS s certifikátem, který si PC vyrobí samo. QR kód nese jeho otisk, takže aplikace přijme jen *vaše* PC (pinning) – nikdo ve stejné Wi-Fi nemůže poslouchat. Od 0.8.2 vzniká certifikát osvědčenou knihovnou `cryptography`/OpenSSL.
- **Nový certifikát:** nikdy / při každém startu (výchozí) / každých X dní nebo týdnů. Spárované telefony ho převezmou samy.
- Prohlížeč na každý certifikát jednou upozorní (je vlastnoručně vyrobený) – to je v pořádku.

## Zůstává spárováno (1.2.2)

- Párovací kód, párovací heslo, klíč Steam API, klíč IsThereAnyDeal a klíč AI se ukládají **zašifrované** v `config.json` (Windows DPAPI – otevře je jen váš účet Windows na tomto PC). Čitelné hodnoty starších verzí se při prvním startu zašifrují. Po restartu aplikace nebo PC se telefon prostě zase připojí.
- Aplikace v telefonu si párování drží v jeho zabezpečeném úložišti (Keystore / klíčenka).
- **Nová IP adresa?** Aplikace se domácí sítě zeptá na své PC (podle ID vytvořeného z párovacího hesla) a novou adresu převezme sama. iPhone: aplikace instalované mimo App Store toto hledání posílat nesmějí – novou adresu jednou napište.

## Jednorázové kódy (1.2.2)

- Aplikace už neposílá pevný kód, ale **8místný jednorázový kód** (TOTP, RFC 6238, HMAC-SHA256), který se mění každých 30 sekund a vzniká z párovacího hesla. Kód, který někdo zachytí, je o půl minuty později bezcenný.
- Nové párování dostane náhodné **heslo o 128 znacích**. *🔑 Heslo pro jednorázové kódy …* vytvoří nové nebo vezme vaše (16–128 viditelných znaků). Jeho změna odpojí každý telefon – naskenujte QR kód znovu.
- Hodiny telefonu a PC se mohou trochu lišit; aplikace to opraví sama. Stránka v prohlížeči dál používá párovací kód.

## Nastavení aplikace (1.2.2)

Ozubené kolo v aplikaci: **Úvodní obrazovka** – automaticky (rovnou na PC, když se ukazuje jen jedno), vždy přehled, naposledy otevřené PC, nebo jedno pevné PC. **Zobrazená PC** – skryjte PC, která nepoužíváte; zůstanou spárovaná.

## Aplikace v telefonu: rovnou k hlavnímu PC (2.2.4)

- **Přehled lze vypnout:** pak se aplikace vždy otevře s vaším hlavním PC a šipka vlevo nahoře zmizí. Vaše ostatní PC a „Přidat PC“ jsou potom v záložce Nastavení. Najdete to úplně nahoře v nastavení aplikace, pod *Úvodní obrazovka*, a hlavní PC se volí také tam.
- **Cesta je vidět:** pod názvem PC teď vidíte, jak je telefon připojený: domácí síť, Tailscale nebo Cloudflare.

## Aplikace v telefonu: ping a seznam změn (2.2.6)

- **Tlačítko ping:** v přehledu pod kartami. Stiskněte, počkejte a objeví se milisekundy za celou cestu z telefonu k PC a zpět i to, kudy vedla. Klepnutí na kartu ukáže poslední měření, co se měří a možnosti.
- **Seznam změn v aplikaci:** klepněte v nastavení na verzi aplikace: každá verze, od nejnovější, ve vašem jazyce, s hledáním a značkami pro verzi v telefonu a na PC. Kopie zůstává v telefonu, takže ho lze číst i bez internetu.

## Aplikace v telefonu: historie pingů (2.3.3)

- **Každý ping se uchová:** PC zapisuje každé měření do své databáze mezipaměti a telefon si odtud načte historii, za den, týden nebo celou. Nový telefon nebo znovu nainstalovaná aplikace ukáže stará měření hned. Na PC to lze vypnout nebo nastavit, jak dlouho se pingy uchovávají.
- **Dva směry:** z telefonu k PC měří telefon, z PC k telefonu měří PC. V obou případech jde o cestu tam a zpět, protože jednosměrný čas by vyžadoval dvoje hodiny, které se shodnou na milisekundu.

## Aplikace v telefonu: protokol jako miniterminál (2.4.8)

- **Načítání jako v hackerském filmu:** otevřete *Protokol* a skutečný protokol PC prosviští řádek po řádku. Každý stavový řádek je změřený: cesta k PC, šifrování, jak rychle PC odpovědělo a kolik řádků už je tu, číslem i v procentech.
- **Zůstává živý:** nové řádky se dole objevují samy. Posuňte nahoru a čtěte v klidu, jediným klepnutím se vrátíte k nejnovějšímu řádku. Celý protokol lze zkopírovat. Po restartu programu PC ukáže i poslední řádky z doby předtím.
- **Už žádné „prázdné“ omylem:** stránka tvrdila „Protokol je prázdný“, i když se teprve načítalo nebo PC neodpovídalo. Teď řekne, co se děje a proč. Na iPhonu pozadí navíc zase vyplní celou šířku.
- **Vše nastavitelné:** rychlost (nebo žádná show), jednou za návštěvu nebo pokaždé, zelená, jantarová, bílá nebo barva aplikace, počet řádků, velikost písma a zalamování řádků.

### Protokol v telefonu je živý a tak dlouhý, jak chcete (2.7.4)

- **V reálném čase:** nový řádek je v telefonu ve chvíli, kdy ho PC zapíše, i na cestách přes vaši schránku Cloudflare. Dosud přicházely celé balíky řádků každých pár sekund.
- **Tolik řádků, kolik chcete:** zvolte 100, 200, 500, 1000, 2000, 5000 nebo všechno v souboru protokolu, přímo nahoře na stránce protokolu. Všechno jen prosviští a i obrovský soubor je na obrazovce rychle.
- **Celý soubor protokolu:** telefon teď ukazuje, co PC zapisuje do svého souboru protokolu, nejen řádky v okně programu. Můžete přepnout zpět a zvolit si živě, každých 3, 5 nebo 15 sekund, nebo jen ručně.
- **Co je potřeba:** PC i aplikace v telefonu od této verze. U staršího PC se stránka dívá po nových řádcích každé 3 sekundy.

### Protokol se při načítání už nepřeruší (2.8.3)

- **Opravdu dorazí všechno:** při volbě „Všechny“ se protokol mohl zastavit po pár tisících řádků, protože jediná ztracená odpověď ukončila celé načítání. Na mobilních datech, přes VPN nebo vaši schránku Cloudflare se to stane snadno. Teď se aplikace sama zeptá znovu a pokračuje přesně na stejném řádku, nic nechybí a nic není dvakrát.
- **Přizpůsobí se připojení:** na rychlém připojení části rostou, na špatném se zmenšují. Když je spojení pryč déle, vše dosud načtené zůstává a protokol pokračuje sám, jakmile se vrátí, nebo přes „Pokračovat v načítání“. Nová k tomu musí být jen aplikace v telefonu.

## Řekněte svému PC, co má dělat: hlasové příkazy v aplikaci v telefonu (3.1.1)

- **Řekněte to, nebo napište:** stránku otevře tlačítko mikrofonu na přehledu. Funguje „Spusť Portal 2“, „Zastav všechno“ i „12 her najednou“ a PC hru najde, i když název slyšelo jen napůl.
- **Nejdřív ukázat, pak provést:** vidíte, co bylo slyšet a co by PC udělalo, a provede se to až po vašem klepnutí. Pokud chcete, provede se to po 3 sekundách, nebo se ptá jen při nejistotě. Odemykání achievementů vždy potřebuje vlastní klepnutí.
- **Žádná nová služba, žádné náklady:** poslouchá rozpoznávání řeči v telefonu, větě porozumí vaše PC, a to ve 35 jazycích. Aplikace pro Android k mikrofonu přístup nedostane; iPhone se jednou zeptá.
- **iPhone: i se Siri a Zkratkami:** „Příkaz pro GAMING-PC“ se zeptá na větu, zopakuje, čemu rozuměl, a pak to udělá.

## Aplikace pro Android: od základu přestavěná ve stylu Pixelu (2.5.0)

- **Vlastní stavební kameny Googlu:** aplikace pro Android teď používá nejnovější vzhled Googlu, Material 3 Expressive: barvy vaší tapety, velká čísla, pohyblivé vlny postupu a skutečné obaly her. Vypadá i pohybuje se jako aplikace telefonu Pixel.
- **Všechno je zase tu:** přišly s ní všechny stránky, zprávy i nastavení, k tomu celkové hodiny živě na dvě desetinná místa a dlaždice do rychlého nastavení. Stahování se zmenšilo z 58 MB na necelé 4 MB.
- **Spárovat ještě jednou:** nainstalujte ji přes starou aplikaci a znovu naskenujte QR kód svého PC. Aplikace vám to připomene. Na PC se nic nemění. Android 17 se navíc zeptá, jestli smí aplikace mluvit se zařízeními ve vaší domácí síti.
- **Dvě opravdové aplikace:** obě aplikace v telefonu jsou teď napsané v jazyce svého telefonu, společný kód Flutter je pryč. Zvláštní soubor pro iPhony s iOS starším než 17 proto končí verzí v2.4.9.

## Ohlédnutí za rokem je teď i v telefonu (2.7.7)

- **Osobní spis vašeho PC k listování:** obálka, docházka, směny, služby, vyznamenání a pracovní posudek, se stejnými čísly jako v aplikaci pro PC. Razítko dopadne i tady a ucítíte ho.
- **Se Steam Replay:** vlastní čísla Steamu stojí vedle čísel vašeho PC. Steamu se ptá PC, takže vaše přihlášení zůstává na PC.
- **Kde to najdete:** celý rok na stránce „Knihovna“ a kolem Nového roku přímo na první stránce aplikace v telefonu. Můžete se podívat i na starší roky.
- **Platí, co jste zvolili na PC:** skryté názvy, střízlivý posudek i stránka se Steam Replay se přebírají. PC i aplikace v telefonu potřebují tuto nebo novější verzi.

## Informační tabule po výpadku internetu (2.5.1)

- **Informační tabule v telefonu:** až příště otevřete aplikaci v telefonu, jednou se přes ni zobrazí tabule: jak dlouho bylo PC pryč, co běželo dál a co dorazilo. Zpráva vám řekne, kdy je PC zpátky a jak porovnání dopadlo.

### Odškrtněte výpadky internetu, dohledejte je později a uvidíte všechny IP adresy (2.8.5)

- **Odškrtnuto znamená pryč:** upozornění na výpadek má tlačítko „Označit jako přečtené“. Potom zmizí z přehledu, na PC i ve všech telefonech. Dřív tam zůstávalo celý den.
- **Historie výpadků:** PC si zapisuje, kdy byl internet pryč, na jak dlouho a jestli potom všechno dorazilo na Steam. PC i telefon to ukazují pod „Internet a IP adresy“, s počtem, celkovou dobou a nejdelším výpadkem. Jak dlouho se to uchovává, jestli se počítají krátké výpadky a jestli se to vůbec zapisuje, je na vás (*Nastavení → Mezipaměť*).
- **Které zařízení má kterou IP:** stejná stránka vypisuje adresy PC a vašich telefonů: domácí síť, mobilní síť, VPN a adresu, kterou vidí internet, i se zemí. Klepnutím ji zkopírujete. Adresa na internetu pochází od Cloudflare; lze to vypnout.
- **Cloudflare zůstává Cloudflare:** aplikace v telefonu někdy tvrdila „domácí síť“, i když byla připojená přes Cloudflare. „Zatím neznámý“ si vyložila jako „doma“. Teď ukazuje cestu, kterou poslední odpověď skutečně přišla, a dokud žádná nebyla, neukazuje nic.

### Nástražný drát: kolik chybí, proč a jak to napravit (2.8.6)

- **Konec hlášky „něco je špatně“:** nástražný drát vyjmenuje každou postiženou hru, s hodinami v aplikaci, hodinami na Steamu, rozdílem mezi nimi a dobou, odkdy Steam nepočítá. Pod tím je pravděpodobná příčina, například výpadek internetu s časy, na PC i v telefonu.
- **Oprava jediným klepnutím:** „Restartovat hru“ hru ukončí, znovu spustí a dožene chybějící čas. S volbou „Opravovat automaticky“ to aplikace dělá sama, nejvýš dvakrát na hru; potom poradí, co dalšího pomůže. Obojí lze vypnout a stránka ukazuje, co bylo opraveno a jestli Steam zase počítá.
- **Dřívější poplach:** aktualizace aplikace už nespustí čekání znovu od začátku. U hry, která už skončila, stačí k poplachu 30 chybějících minut místo tří hodin. Obě hranice jsou v nastavení.

## Aplikace pro Android se aktualizuje sama (2.5.2)

- **Aktualizuje se sama (Android):** aplikace hledá na GitHubu novou verzi, stáhne ji a nainstaluje. Jednou jí dovolte instalovat aplikace; od Androidu 12 se pak už neptá. Starší telefony ukážou dotaz Androidu pokaždé. Tlačítko, které to udělá hned, je nahoře v „Co je nového“.
- **Jak se vám líbí:** instalovat sama, stáhnout a zeptat se, jen říct, nebo vypnuto. Pod „Pokročilé“: jak často se dívá, jen přes Wi-Fi, kdy smí instalovat, jen při nabíjení.
- **Před instalací zkontrolováno:** aplikace porovná kontrolní součet souboru s tím na GitHubu a jeho podpis s vlastním. Soubor, který nesedí, se smaže.
- **iPhone:** Apple nedovoluje, aby se aplikace nainstalovaná z počítače sama nahradila. Aplikace řekne, že je nová verze, a zavede vás k souboru.

## Aplikace pro Android: zpátky ke starší verzi a nový název (2.7.5)

- **Zpět ke starší verzi:** otevřete v seznamu změn aplikace pro Android starší verzi a klepněte na „Vrátit se na …“. Varování řekne, co se může pokazit a o co přijdete. „Pokračovat“ zůstane 10 sekund zamčené. Aplikace soubor z GitHubu před použitím zkontroluje.
- **Od v2.7.5 zůstává všechno:** tyto verze se nahrazují oběma směry, i se spárovanými PC, nastavením a zprávami. Aplikace si nastavení nejdřív zapíše a po návratu doplní, co stará verze vynechala.
- **Starší než v2.7.5:** to Android dovolí až po odinstalování a tím se z telefonu smažou spárovaná PC, nastavení i zprávy. Aplikace uloží zkontrolovaný soubor do „Stažené soubory“ a ukáže zbývající tři kroky. Na PC se nic nemění.
- **Automatické aktualizace potom:** ve výchozím stavu vám aplikace o nových verzích jen řekne, takže sama zase nevyšplhá nahoru. Zvolíte to pod *Nastavení aplikace → Aktualizace aplikace → Pokročilé*.
- **Nový název:** aplikace v telefonu se na Androidu i iPhonu nově jmenuje *SIA: Remote Control*, pod ikonou zkráceně *SIA Remote*. SIA znamená Steam Idle Automation. Spárovaná PC zůstávají. Cesta zpět na iPhonu neexistuje, protože ji Apple nedovoluje.

## Android: widget na domovskou obrazovku (3.1.0)

- **Vaše PC na ploše telefonu:** widget ukazuje postup, zbývající čas a běžící hry s obrázky, které se plní barvou, jak se blíží k cíli. Přizpůsobí se své velikosti, od úzkého proužku po celý seznam. Klepnutí otevře odpovídající stránku nebo hru, jedno tlačítko se zeptá znovu, druhé spouští nebo zastavuje. Achievementy umí widget jen zastavit, protože aplikace se před odemykáním ptá.
- **Každý widget s vlastním nastavením:** které PC, herní doba, achievementy, Free Packages nebo všechno na jeden pohled, světlý nebo tmavý, průhlednost, velikost textu, počet a pořadí her a mnoho dalšího. Přidáte ho v nastavení aplikace nebo podržením volného místa na ploše; od Androidu 12 ho změníte podržením widgetu.
- **Šetrný k baterii, i mimo domov:** ptá se každých 30 minut (nastavitelné, nebo jen po klepnutí), při slabé baterii se pozastaví a funguje i přes vaši schránku Cloudflare. Když je otevřená aplikace nebo zapnuté „Hlásit hned“, prostě poslouchá s nimi. Když PC není dostupné, zůstanou poslední čísla i se svým časem. V demu ukazuje jen vymyšlené PC.
- **Android: „Zobrazovat obrázky her“ lze vypnout:** pak aplikace ani widget nenačítají obrázky ze Steamu. Zásady ochrany osobních údajů tento přepínač už slibovaly, ale dosud ho měla jen aplikace pro iPhone.

## iPhone: widget dohání Android (3.1.3)

- **Velká verze, zbývající čas a tlačítka:** widget je teď i velký a na iPadu extra velký, se seznamem běžících her, jejichž obrázky se plní barvou. Ukazuje zbývající čas. Jedno tlačítko se zeptá znovu, druhé spouští nebo zastavuje, obojí bez otevření aplikace. Achievementy tam lze jen zastavit, protože aplikace se před odemykáním ptá.
- **Každý widget s vlastním nastavením:** podržte ho a zvolte „Upravit widget“. Které PC, která oblast nebo všechno na jeden pohled, světlý nebo tmavý, barva, velikost textu, počet a pořadí her, jak často se ptá a mnoho dalšího.
- **Ptá se PC sám:** každých 30 minut, pokud nezvolíte jinak, i přes vaši schránku Cloudflare. V režimu nízké spotřeby se pozastaví. Když PC není dostupné, zůstanou poslední čísla i se svým časem.
- **Prázdný widget řekne proč:** klepnutí vede na novou stránku v aplikaci s důvodem, návodem a náhledem. Soubor pro iPhone teď uvádí šuplík, který aplikace sdílí s widgety, aby ho AltStore a SideStore mohly nastavit. Se Sideloadly a bezplatným Apple ID zůstane widget nejspíš dál prázdný.

## Nastavení v telefonu v novém pořadí, od začátku všude stejně (3.1.5)

- **Všechna nastavení PC na jednom místě:** úplně dole na stránce PC v aplikaci v telefonu je teď položka „Všechna nastavení PC“. Je v ní i stránka vzhledu PC a odtud funguje i mnoho tlačítek, třeba nová kontrola nebo zkušební zpráva. Co jde jen na PC, jako zadávání klíčů, přihlašování a mazání, je tam uvedené jménem, místo aby prostě chybělo.
- **Všude stejná nastavení, zapnuto od začátku:** hned nad tím zvolíte, zda a co se sdílí. Vaše PC a jeho telefony se teď domluví samy. Telefon to jednou řekne a jedno klepnutí to zruší a vrátí jeho vlastní nastavení. Kdo dřív řekl ne, má klid.
- **Nový přepínač na PC:** „Zahrnout telefony do synchronizace“ v nastavení ovládání z telefonu, zapnuto od začátku. Telefony, které nesmějí měnit nastavení, se vynechávají.
- **Dál se nikdy nesdílí:** vzhled, barvy a všechno tajné. Čím by si telefon mohl sám zavřít dveře, to se dál mění jen na PC.

## Aplikace pro Android a iPhone na stejné úrovni (3.1.4)

- **Android, bez otevření aplikace:** živý postup lze omezit na herní dobu, achievementy nebo balíčky zdarma, jedním tlačítkem zastaví všechno a ukazuje odpočet k další hře, která skončí. Podržení ikony aplikace nabídne stav, herní dobu, balíčky zdarma a zastavení.
- **Android, v aplikaci:** spouštějte a zastavujte hru přímo ze seznamu, sdílejte její stránku v obchodě, filtrujte její achievementy a podívejte se, kdy jste je odemkli. Nová nastavení: jak často se čísla obnovují, otázka před zastavením, vibrace a skrytý náhled v přepínači aplikací (Android 13 a novější).
- **iPhone:** seznamy se načítají dál samy, když dojdete na konec. Když iOS blokuje fotoaparát nebo oznámení, aplikace to teď řekne a dovede vás ke správnému nastavení, místo aby ukázala černý obraz nebo nic.
- **V jednom kroku:** tato nastavení teď cestují mezi Androidem a iPhonem, včetně toho, které hodiny počítá žebříček. Barvy a vzhled zůstávají na každém zařízení zvlášť. Co dovoluje jen jeden systém, zůstává tam, třeba samočinná aktualizace na Androidu.

## Tlačítko Uložit, místo aby se všechno měnilo hned (3.1.6)

- **Tlačítko Uložit:** nastavení, která znovu sestavují běžící seznam (minuty na hru, cíl, pořadí, vyloučení a další), teď čekají, dokud nestisknete „Uložit“. Uložení zastaví všechny běžící hry a spustí je znovu s novým nastavením. Čas, který běžely, se počítá.
- **Android a iPhone:** stejná nastavení tam mají stejné tlačítko. Více změn jde do PC společně.

## Porovnat achievementy (3.2.6)

- **I na Androidu a iPhonu:** „Porovnat achievementy“ na stránce statistik v aplikaci a na stránce každé hry: pořadí, jeden přítel a každý achievement hry s datem. Na PC rozhodujete, které telefony to smějí vidět (`remote_friend_achievements`): jako u hodin, všechny, ty s právem „Ovládat“, jen telefony správců, nebo žádný. Cestou je to šifrované a telefon si nic z toho neukládá.

## Celá aplikace v telefonu v reálném čase (3.7.1)

- **Co se děje na PC, je hned v telefonu:** každá stránka, která ukazuje něco z vašeho PC, se obnovuje sama, až jednou za sekundu. Platí to pro přehled, seznamy, statistiky, stahování i všechny ostatní. Dosud se každá stránka ptala znovu každých pár sekund.
- **Cestuje jen to, co se změnilo:** PC čeká, až bude něco jinak, a pak pošle jen tu část. Když se nic neděje, neposílá se skoro nic.
- **Zdarma i na cestách:** přes vaši schránku Cloudflare teď aplikace drží jednu otevřenou linku, dokud se do ní díváte. Cloudflare počítá dvacet zpráv na ní jako jeden požadavek. PC počítá také: po mnoha hodinách za den posílá řidčeji, každých 5 a později každých 30 sekund, aby bezplatný limit vydržel.
- **Nastavte svou schránku ještě jednou:** otevřená linka potřebuje její novou verzi. PC vám to řekne, zabere to pár kliknutí a žádný telefon se nemusí znovu párovat. Do té doby se aplikace na cestách ptá každých pár sekund jako dřív.
- **Android i iPhone:** umí to obě aplikace. V nastavení aplikace nabízí „Aktualizace v reálném čase“ volby „Vždy“, „Jen přímou cestou“ a „Vypnuto“. Na skutečném iPhonu to ještě nebylo vyzkoušeno.

## Herní večer s přáteli ze Steamu (3.6.7)

- **Na Androidu i iPhonu:** stejné skupiny, filtry i los, také v demu. Na PC rozhodujete, které telefony to smějí vidět (`remote_night`): jako u hodin, všechny, ty s právem „Ovládat“, jen telefony správců, nebo žádný. Jména cestují šifrovaně a telefon si nic z toho neukládá.
- Jména vašich přátel a to, které hry mají, pak jdou z tohoto PC na telefon, vždy po šifrovaném spojení. Steam obojí stejně ukazuje všem a telefon nic z toho neukládá.

## Porovnejte svou herní dobu s přáteli i v telefonu (3.2.1)

- **Android a iPhone:** porovnání s přáteli na Steamu se teď otevře ze stránky statistik v aplikaci: vaše místo, kdo je těsně nad vámi a pod vámi, všichni v pořadí a každá hra vedle přítele, který ji hrál nejvíc. Všechny hodiny nebo poslední dva týdny, s hledáním.
- **Jeden přítel:** klepněte na jméno a uvidíte vedle sebe každou hru, kterou máte oba, všechny, nebo jen ty, kde jeden z vás vede. „Načíst znovu“ se přes PC znovu zeptá Steamu.
- **Jména zůstávají ve vašich rukou:** jdou jen do spárovaných telefonů a jen po šifrované lince a telefon si nic z toho neukládá. Které telefony je smějí vidět, nastavíte na PC: všechny, ty s právem „Ovládat“, jen telefony správců, nebo žádný (`remote_friends`).

## Oba časy v telefonu: pro hry, které máte teď, a se všemi balíčky zdarma (3.7.2)

- **Poločas, poctivě řečeno:** dokud běží Free Packages, ukazuje stránka Herní doba v telefonu dva časy, každý se svými procenty, na Androidu i iPhonu stejně: dokud nebudou hotové hry, které máte teď, a dokud nebude hotové všechno, co Free Packages ještě přinese. Pod tím stojí, kolik balíčků ještě přijde a kdy má být všechno hotové. Ukazuje to i stránka v prohlížeči.
- **Jeden odhad pro všechny:** aplikace pro PC, telefony i stránka v prohlížeči teď počítají se stejnými čísly. Dosud telefony nevěděly, že Free Packages stále přidává hry ani že achievementy ubírají místa herní době.

## Přihlášení ke Steamu telefonem zase funguje, s varováním, než skončí (3.7.3)

- **Steam to chce vidět na vlastní oči:** aplikace Steam už nepřijme přihlašovací odkaz, který otevře jiná aplikace, trvá na skenování. Proto teď PC ukáže QR kód velký přede vším ostatním a aplikace v telefonu vede ke skeneru Steamu, na Androidu i iPhonu stejně. Když je aplikace Steam na druhém zařízení, může kód ukázat sám telefon.
- **Varování, než zhasnou světla:** když se přihlášení už nedokáže samo obnovit, třeba po nové instalaci Windows, PC i telefon to řeknou ještě v době, kdy funguje, i s počtem zbývajících hodin. Dosud o den později prostě přestalo. Obojí lze vypnout.

## Herní doba se skládá z bloků, na vlastní stránce (3.1.7)

- **Bloky místo dlouhého seznamu nastavení:** co běží, jak dlouho a v jakém pořadí, se teď nastavuje přímo na stránce Herní doba. Plán se skládá z bloků, které běží po sobě, třeba: nejdřív placené hry na 36 až 384 hodin, pak každá bezplatná hra na 10 hodin. Plánů můžete mít víc a přepínat mezi nimi.
- **Android a iPhone:** stejné bloky se otevřou ze stránky Herní doba v aplikaci.

## Hlídač karet (3.3.1)

- **I na Androidu a iPhonu:** stránka sběratelských karet říká, kdy se PC dívalo naposledy, kdy se podívá znovu a proč čeká. Jsou tam i všechna nastavení.

## Sledujte a zálohujte své mody z Workshopu (3.5.9)

- **Na Androidu i iPhonu:** stejný seznam s hledáním a filtry, také v demu. Odtud můžete spustit nový pohled nebo kopii; soubory vždy zůstávají na PC a složky se nikdy neposílají.
- Telefony vidí mody s jejich stavem a velikostí, nikdy složku tohoto PC. Kopie vždy končí na PC. Skryté hry zůstávají skryté.

## Programy, které se spustí a skončí s vašimi hrami (3.5.8)

- **Na Androidu i iPhonu:** vidíte, které programy jsou otevřené a co se stalo naposledy, také v demu, a každý můžete zapnout nebo vypnout. Telefon nemůže program přidat ani spustit a nikdy nevidí soubor ani složku.
- Telefon vidí názvy programů, zda jsou otevřené a co se stalo naposledy, nikdy soubor ani složku. Telefony, které smějí ovládat, mohou program zapnout nebo vypnout. Přidat ani spustit ho nemohou.

## Vaše hry z jiných obchodů, porovnané se Steamem (3.5.6)

- **Na Androidu i iPhonu:** stejný seznam s hledáním a filtry, také v demu. Složky se nikdy neposílají, skryté hry zůstávají stranou a vy rozhodujete, které telefony to smějí vidět.
- Telefon dostane názvy, obchody, zda je hra nainstalovaná, vaše hodiny a shodu se Steamem. Nikdy nedostane složku. Skryté hry zůstávají stranou.

## Vlastní poznámky, hodnocení a stavy ke každé hře (3.5.5)

- **Na Androidu i iPhonu:** čtěte, pište, hodnoťte a připínejte na gauči, také v demu. Pokud se poznámka mezitím změnila na PC, nic se nepřepíše; místo toho se to dozvíte. Telefon si nenechává kopii a vy rozhodujete, které telefony smějí poznámky vidět.
- Telefon dostane vše, co jste napsali, vaše hodnocení, stavy a hodiny, vždy šifrovaně. Nic z toho si nenechává. Telefony, které smějí ovládat, mohou i psát. Skryté hry zůstávají stranou.

## Prohlédněte si uložené hry ve svém cloudu Steamu a zkopírujte si je na PC (3.5.3)

- **Na Androidu i iPhonu:** stejný seznam s hledáním a filtrem, také v demu, a tlačítko, po kterém PC zkopíruje jednu hru nebo všechny. Kopie vždy skončí na PC a telefon nevidí žádné názvy souborů.
- Telefony vidí hry s počtem a velikostí souborů, nikdy názvy souborů ani obsah. Kopie jdou vždy na PC. Skryté hry zůstávají mimo.

## Kolik lidí právě hraje vaše hry (3.5.2)

- **Na Androidu i iPhonu:** stejný seznam s hledáním a filtrem, také v demu. Skryté hry zůstávají stranou.
- Telefon dostane názvy vašich her, kolik lidí je právě hraje a vaše vlastní hodiny. Skryté hry zůstávají stranou.

## Prohlédněte si, změňte a vraťte možnosti spuštění všech svých her (3.5.0)

- **Na Androidu i iPhonu jen ke čtení:** možnost spuštění může spustit jakýkoli program, takže žádný telefon ji nemůže změnit. Hesla a klíče v nich se začerní dřív, než je PC pošle.
- Jen ke čtení: možnosti spuštění umějí spustit jakýkoli program, proto se mění jen na PC. Hesla a klíče v nich jsou začerněné, skryté hry zůstávají stranou.

## Zjistěte, která DLC vašim hrám chybí a kolik stojí (3.4.9)

- **I na Androidu a iPhonu:** stránka „DLC vašich her“ v knihovně ukazuje stejné seznamy. Telefon si nic z toho neukládá.
- Telefon dostane názvy a ceny chybějících DLC a kolik DLC u které hry máte. Skryté hry zůstávají mimo.

## Zjistěte, které z vašich her už se nedají koupit (3.4.7)

- **I na Androidu a iPhonu:** stránka „Už se neprodává“ v knihovně ukazuje stejný seznam. Telefon si nic z toho neukládá.
- Telefon dostane názvy těchto her, odkdy jsou pryč a kolik hodin v nich máte, na přání i ty z vašeho seznamu přání. Skryté hry zůstávají stranou.

## Stahování Steamu na jeden pohled (3.4.6)

- **I na Androidu a iPhonu:** stránka „Stahování Steamu“ v knihovně ukazuje totéž. Telefon, který smí ovládat, může nechat idlování uvolnit místo nebo pokračovat. Telefon si nic z toho neukládá.
- Telefon dostane názvy a velikosti toho, co Steam stahuje a stáhl, rychlost a zda idlování uvolňuje místo. Žádné složky. Telefon, který smí ovládat, může nechat idlování uvolnit místo nebo pokračovat.

## Zpracujte svou hromadu hanby (3.4.4)

- **I na Androidu a iPhonu:** stránka „Hromada hanby“ v knihovně ukazuje stejné seznamy. Telefon, který smí ovládat, může nastavit i stav hry. Telefon si nic z toho neukládá.
- Telefon dostane názvy vašich her s jejich stavem, vaše vlastní hodiny, dobu dohrání a kdy jste naposledy opravdu hráli. Může také nastavit stav hry.

## Vitrína trofejí s vašimi nejvzácnějšími achievementy (3.4.3)

- **I na Androidu a iPhonu:** stránka „Vitrína trofejí“ v knihovně ukazuje stejné seznamy i přepínač. Telefon si nic z toho neukládá.
- Telefon dostane názvy vašich nejvzácnějších achievementů s jejich hrami, body a součty. Skryté hry zůstávají stranou.

## Deník toho, co jste opravdu hráli (3.4.1)

- **I na Androidu a iPhonu:** stránka „Herní deník“ v knihovně ukazuje stejné seznamy. Telefon si z něj nic nenechává a nemůže nic smazat.
- Telefon se dozví, kdy a jak dlouho jste kterou hru hráli, a skutečné hodiny vaší knihovny. Z telefonu nelze nic změnit ani smazat.

## Které hry mohou pryč, když je disk plný (3.4.0)

- **I na Androidu a iPhonu:** stránka „Uvolnit místo“ v knihovně ukazuje každý disk a stejný seznam. Telefony, které smějí PC ovládat, mohou hru ochránit. Z telefonu nelze nic odinstalovat.
- Telefon dostane krátký název každého disku, jeho volné místo a u každé hry název, velikost, vlastní hodiny, poslední hraní a stáří zálohy uložených her. Žádné složky. Z telefonu nelze nic odinstalovat.

## Screenshoty se samy kopírují do vaší vlastní složky (3.3.8)

- **I na Androidu a iPhonu:** stránka „Screenshoty“ v knihovně ukazuje, kolik obrázků která hra má a kolik z nich má kopii. Telefony, které smějí PC ovládat, mohou nechat nové zkopírovat. Malé náhledy v telefonu jsou vypnuté, dokud je na PC nepovolíte, protože na screenshotech mohou být chaty nebo jména.
- Do těchto telefonů jdou jen názvy her, počty, data a velikosti. Telefon, který smí ovládat, může nechat zkopírovat i nové obrázky.
- Vypnuto, dokud to nezapnete, protože screenshoty mohou ukazovat chaty nebo jména. Posílá se jen malý náhled Steamu, široký asi 200 pixelů, po šifrované lince a jen když v aplikaci otevřete hru. Telefon ho neukládá.

## Kontrola Steamu si všimne, když Steam něco změní (3.3.7)

- **I na Androidu a iPhonu:** stránka „Kontrola Steamu“ v knihovně ukazuje každý řádek, nejdřív ty, které stojí za pohled. Telefony, které smějí PC ovládat, mohou kontrolu spustit. Na PC vybíráte, které telefony ji vidí.
- Stránka ukazuje jen to, které odpovědi jsou podle očekávání, nikdy to, co v nich stojí.

## Vaše úroveň na Steamu a nejlevnější cesta nahoru (3.3.5)

- **I na Androidu a iPhonu:** stránka „Úroveň na Steamu“ v knihovně ukazuje úroveň, cíl i seznam. Telefony, které smějí PC ovládat, ho mohou nechat znovu se zeptat Steamu a hledat levnější sady. Na PC vybíráte, které telefony ji vidí.
- Do těchto telefonů jde vaše úroveň, vaše XP a odznaky nejlevnější cesty. Telefon, který smí ovládat, může PC také nechat zeptat se Steamu znovu.

## Uložené hry se zálohují samy (3.3.4)

- **I na Androidu a iPhonu:** stránka „Uložené hry“ v knihovně ukazuje, které hry mají zálohy, z kdy a jak velké. Telefony, které smějí PC ovládat, tam mohou zálohu spustit. Do telefonu nikdy nejde žádný soubor a zálohy se vracejí jen na PC.
- Do těchto telefonů jdou jen názvy her a datum a velikost záloh, nikdy soubor. Telefon, který smí ovládat, může zálohu také spustit.

## Vysněné ceny pro váš seznam přání (3.3.3)

- **I na Androidu a iPhonu:** stránka „Seznam přání a hlášení slev“ v knihovně ukazuje ceny, nejnižší ceny a konec nabídky, s hledáním a filtry. Telefony, které smějí PC ovládat, tam mohou nastavit ceny na přání. Na PC vybíráte, které telefony seznam vidí, a telefon si nic nenechává.
- Seznam, jeho ceny a vaše přání pak jdou z tohoto PC do těchto telefonů, jen po šifrované lince. Změnit přání může jen telefon, který smí ovládat.

## Koupit chybějící karty (3.2.7)

- **I na Androidu a iPhonu:** „Koupit chybějící karty“ ve statistikách a na stránce sběratelských karet. Počítá PC, telefon otevře stránku Steamu ve svém prohlížeči, kde musíte být přihlášení.
- Na Steamu zkontrolujte ceny a stiskněte tam tlačítko. Steam zadá nákupní objednávky a potřebuje dost peněz ve vaší peněžence Steam. Koupené karty nelze týden prodat ani vyměnit. Nákupní objednávky, které ještě čekají, se tu nepočítají.
- **Všech, nejen prvních deseti:** počítač teď postupně načítá ceny všech vyhovujících sad, ať je telefon otevřený, nebo ne. Ptá se Steamu dost pomalu, takže dlouhý seznam trvá několik hodin. Po restartu pokračuje tam, kde skončil. (3.9.8)
- **Stará cena zůstává vidět, s datem:** dříve po šesti hodinách zmizela a byla z ní zase „cena neznámá“. Košík se dál nikdy neplní podle starých cen; počítač se Steamu nejdřív zeptá znovu. (3.9.8)
- **Vidíte, jak daleko to je:** počítač i telefon ukazují například „120 z 507“ a říkají, proč nějaká cena ještě chybí. (3.9.8)
- **Nejdřív dokončit, co je rozdělané:** seznam teď ukazuje jen to, co chybí k dalšímu odznaku každé sady, takže z 22 karet na sadu zbude hrstka. Výpočet až do zvolené úrovně odznaku je vzdálený jedno klepnutí. (4.0.1)
- **Řazení podle vás:** nejméně chybějících karet, nejlevnější, nejhranější nebo podle názvu, teď i v telefonu. (4.0.1)
- **Co to přinese:** stránka říká, kolik odznaků a zhruba kolik peněz stojí další úroveň na Steamu a kolik XP dají všechny otevřené sady dohromady. Kompletní sady a karty, které ještě mohou padnout zdarma, se počítají zvlášť. (4.0.1)

## Neviditelní pro přátele (3.2.9)

- **I na Androidu a iPhonu:** stránky herní doby a achievementů ukazují, zda jste skrytí, a „Ukázat mě teď“ nebo „Znovu mě skrýt“ to pro tento běh změní. V telefonu jsou i všechna nastavení.
- Zatímco se hry idlují, Steam vás přátelům ukazuje jako offline. Potom se vrátí váš původní stav. Na vašem profilu to nic nemění: hodiny a nedávno hrané hry tam zůstávají vidět, jak dovoluje vaše nastavení soukromí.

## Zaplacené ceny (3.3.0)

- **I na Androidu a iPhonu:** stránka „Zaplacené ceny“ v knihovně ukazuje součty, nákupy a lhůty, s hledáním a filtry. Vidí ji jen telefony správců, pokud na PC nezvolíte jinak, a telefon si nic nenechává.
- Co jste koupili a kolik to stálo, pak jde z tohoto PC do těchto telefonů, jen po šifrované lince. Platební údaje se nečtou ani neposílají.

## Prodejte celý inventář vlastním tempem (3.2.5)

- **Android a iPhone:** dokud PC prodává, ukazuje totéž úvodní stránka, s pozastavením, zastavením a rychlostí. Telefon prodej nikdy nespustí ani nepotvrdí.
- **Aby Steam Guard stíhal:** pokud chcete, dejte si po určitém počtu předmětů delší přestávku, čekejte, dokud je příliš mnoho nabídek nepotvrzených, a zvolte pořadí (jako v seznamu, nejdřív nejdražší nebo nejlevnější, hru po hře). Potvrzování zůstává na vás, v aplikaci Steam.

## Skryjte jednotlivé hry ve všech seznamech (3.2.2)

- **Android a iPhone:** klepněte na hru, pak na „Skrýt hru“. Stránka *Seznamy* ukazuje, kolik je jich skrytých, a vrátí jednu nebo všechny.
- **Běží dál:** skrytá hra se dál idluje a dál se počítá do součtů. To je rozdíl proti seznamu vyloučených, který hru zastaví, ale dál ji ukazuje.

## Aplikace pro Android: vyzkoušejte ji bez PC (2.9.0)

- **Demo:** *Vyzkoušet demo* na prázdné úvodní stránce (nebo dole v nastavení aplikace) otevře vymyšlené PC s vymyšlenými hrami. Každou stránku lze otevřít a používat, nic se neodesílá. Aplikace pro iPhone to umí už delší dobu.
- **Co aplikace dělá, na jednom místě:** dole v nastavení aplikace teď najdete, k čemu aplikace je, co na to říkají pravidla Steamu, zásady ochrany soukromí a zdrojový kód.
- **Připraveno pro Google Play:** každé vydání teď obsahuje i soubor pro obchod (`Google-Play.aab`). Aplikace v něm nemá vlastní aktualizace, protože ty tam řeší Google Play. Aplikace z GitHubu se dál aktualizuje sama jako dosud.
- **V demu vidíte jen demo:** dokud je otevřené, týkají se upozornění, trvalá zpráva, dlaždice i widgety jen vymyšleného PC. Vaše skutečné PC idluje dál, ale telefon o něm nehlásí. Když demo opustíte, je samo zpátky a čas v demu se nepočítá jako výpadek. Když demo necháte otevřené a telefon odložíte, ozve se vaše PC asi po hodině zase. (2.9.9)
- **Android: „Postup živě“ zhasne hned:** postup ve stavovém řádku dřív po vypnutí zůstával až čtyři minuty, protože telefon ještě čekal na odpověď PC. Teď zmizí okamžitě a zůstane pryč, i když upozornění vypnete a zase zapnete. Malá tichá zpráva patří k volbě „Hlásit hned“; Android ji vyžaduje, dokud je linka otevřená. (2.9.9)

## Spravovat telefony: každý telefon s vlastním klíčem a vlastními právy (2.5.7)

- **Každý telefon zvlášť:** *Nastavení → Ovládání z telefonu* vypíše všechny spárované telefony s názvem, zařízením, kdy byly naposledy vidět a jakou cestou. Každý lze zvlášť přejmenovat a odhlásit, ostatní zůstanou spárované.
- **Práva:** Jen se dívat, Ovládat nebo Správce pro každý telefon. Spravovat ostatní smí jen telefon správce. PC kontroluje práva u každého jednotlivého požadavku; aplikace jen skrývá, co není dovoleno.
- **Odhlášený znamená venku, i na cestách:** každý telefon má teď vlastní klíč k PC i ke schránce Cloudflare. Dosud nový kód schránku před starými telefony nezavřel. PC vás požádá, abyste starší schránku jednou nastavili znovu; telefony si ničeho nevšimnou.
- **Žádné nové párování:** už spárované telefony fungují dál a s novou aplikací si klíč vyzvednou samy. Odhlášený telefon to zdvořile řekne a nabídne nové spárování.
- **I bez okna:** `steam-idle phones` dělá totéž v příkazové řádce a telefon správce to umí v aplikaci v telefonu.

## Nastavení programu v telefonu (2.9.8)

- **Skoro každý přepínač, číslo i volba z programu na PC je teď v telefonu:** pod *Nastavení → Nastavení programu*, se stejnými stránkami jako v okně. Co změníte, platí na PC hned, doma i na cestách.
- **Hledat místo posouvat:** jedno hledání projde všechny stránky. U každého nastavení je vidět, co dělá a co je doporučeno, a jediným klepnutím doporučení vrátíte.
- **Vy rozhodujete, kdo smí:** telefony s právem „Jen se dívat“ se jen dívají. *Telefony s právem „Ovládat“ smějí měnit nastavení programu* lze vypnout. Stránky o přístupu, přihlášení a dalších službách vždy vyžadují telefon správce.
- **Stále jen na PC:** tabulky, přihlášení, tlačítka, vzhled a pár věcí, kterými byste si mohli zamknout dveře před nosem. Hesla a klíče nikdy necestují, telefon jen vidí, jestli nějaké jsou uložené. Další přibude krok za krokem.

## Název tohoto zařízení (2.7.3)

- **Konec bezejmenného „iPhonu“:** PC teď samo ukáže přesný model, například „iPhone 17 Pro“. Už spárované telefony ho nahlásí, až se příště spojí s PC, nikdo nemusí párovat znovu.
- **Název z nastavení iPhonu:** Apple ho před aplikacemi skrývá. Aplikace Zkratky ho číst smí a může ho předat: *Nastavení → Název tohoto zařízení* v aplikaci v telefonu ukáže čtyři kroky. S automatizací zůstane aktuální sám.
- **Nebo vlastní název:** na stejném místě můžete nějaký napsat, nebo vždy ukazovat model. Název zadaný na PC má přednost.

### Telefony s Androidem ukazují svůj model (2.8.7)

- **„Galaxy S24 Ultra“ místo „SM-S928B“:** v seznamu telefonů se teď telefon s Androidem sám objeví pod názvem modelu, pod kterým se prodává. Aplikace si nese přes 12 000 telefonů a tabletů z veřejného seznamu zařízení Googlu, na internetu se nic nehledá.
- **Vy rozhodujete:** *Nastavení aplikace → Název tohoto zařízení* nabízí model (doporučeno), název z nastavení Androidu nebo vlastní. Název zadaný na PC má přednost.
- **Výrobce vpředu, když chcete:** nový přepínač udělá z „Pixel 8“ „Google Pixel 8“ a z „iPhone 17 Pro“ „Apple iPhone 17 Pro“. Je na Androidu i na iPhonu a zpočátku je vypnutý.
- **Žádné nové párování:** už spárované telefony ho nahlásí, až se příště spojí s PC. Od teď hlásí i nový název nebo novou verzi Androidu.
- **iPhone: přepínač výrobce na očích:** „Ukazovat před modelem výrobce“ je teď přímo v *Nastavení aplikace*, ne jen za „Název tohoto zařízení“. Když telefon vystupuje pod vlastním názvem, přepínač řekne, že právě nic nemění. Android to říká také. (2.9.3)

## Messenger mezi PC a telefony, šifrovaný od konce ke konci (2.5.8)

- **Pište si:** nová stránka *Messenger* posílá zprávy z PC do telefonu a zpět. S více telefony jsou k dispozici soukromé chaty i skupiny, i z telefonu do telefonu. Doma přes Wi-Fi, na cestách přes vaši vlastní schránku Cloudflare.
- **Šifrování mezi koncovými zařízeními:** odesílající zařízení každou zprávu zapečetí a otevřít ji mohou jen ta přijímající. Přečíst ji nemůže Cloudflare ani, mezi dvěma telefony, PC uprostřed. Staré klíče se pravidelně zahazují a odhlášený telefon už nové zprávy nedostává.
- **Přísně tajné:** zprávy zakryjte, dokud na ně někdo neklepne, nechte je po přečtení se zničit, porovnejte šedesátimístné bezpečnostní číslo, nebo zničte všechno jedním tlačítkem.
- **Vy rozhodujete:** co oznámení prozradí, jestli ostatní vidí, že jste něco přečetli, jak dlouho zprávy zůstávají a jak často se mění klíče. V aplikaci „Co je chráněné“ říká, co je v bezpečí a co ne.

**Co je chráněné**

- Každá zpráva se zapečetí na odesílajícím zařízení a otevře se až na přijímajících (HPKE s X25519 a AES-256, podepsáno Ed25519). Nepřečte ji Cloudflare, a mezi dvěma telefony ani PC uprostřed.
- PC vidí, kdo komu kdy píše a přibližně kolik. Cloudflare vidí jen to, že něco prochází.
- Klíče k dopisům se pravidelně mění a zahazují. Co si někdo nahraje dnes, za pár týdnů už neotevře, ani s ukradeným zařízením.
- Nechráněné: odemčené nebo napadené zařízení, snímky obrazovky, někdo, kdo vám kouká přes rameno. Dokud neporovnáte bezpečnostní číslo, prvnímu klíči se prostě věří. Budoucí kvantové počítače by nahrané dopisy mohly otevřít.
- Se stejnými nastaveními na všech zařízeních si zúčastněná zařízení sdělují svá nastavení, zapečetěná jako každá zpráva. Nikdo se nezúčastní bez souhlasu přímo na zařízení. Kdo se účastní, může měnit nastavení i ostatním, například kdy se mažou staré zprávy.
- Tento messenger neprověřil žádný nezávislý odborník. Pro skutečné odpalovací kódy prosím dál používejte červený telefon.

**Messenger: stejné nastavení na všech zařízeních (2.9.5)**

- **Jeden přepínač a všechna zařízení se shodnou:** zapněte v nastavení messengeru „Stejná nastavení na všech zařízeních“. Co změníte na jednom zařízení, třeba jak dlouho zprávy zůstávají, změní se na PC i na každém telefonu, který se účastní, u soukromých chatů stejně jako u skupin.
- **Jeden dotaz a pak už nikdy:** každé další zařízení se zeptá jednou a nic se tam nezmění, dokud neodsouhlasíte. Potom to běží samo, i na cestách. Zařízení, které bylo vypnuté, vše dožene, až bude příště online.
- **I skupiny:** skupinu můžete přejmenovat a měnit její členy z každého zapojeného zařízení, nejen z toho, které ji vytvořilo.
- **Vy rozhodujete, co se sdílí:** pod „Co toto zařízení sdílí s ostatními“ si může každé zařízení nechat jednotlivá nastavení pro sebe, nebo se kdykoli zase odpojit. Nastavení cestují zapečetěná jako každá zpráva. Tuto verzi potřebují všechna zařízení.

**Stejné nastavení na všech zařízeních, nejen v messengeru (2.9.7)**

- **Jedna změna a platí všude:** „Stejná nastavení na všech zařízeních“ má teď vlastní stránku v nastavení PC i telefonů. Kromě messengeru zahrnuje to, o čem chcete dostávat zprávy, protokol, ping, seznam změn, aktualizace, cestu k PC a další. PC se připojí s těmi nastaveními, která má s telefony společná.
- **Co zůstává každému zařízení:** vzhled, barvy, velikosti textu, přihlášení, klíče a složky se nikdy nesdílejí. Pod „Sdílené z ostatních nastavení“ může každé zařízení vynechat i celá témata.
- **Už máte zapnuto?** Pak se každé zařízení ještě jednou zeptá, jestli se smějí přidat i ostatní nastavení. Dokud neodsouhlasíte, sdílí se jen messenger. Tuto verzi potřebují všechna zařízení.

## Aplikace pro iPhone s Liquid Glass (1.4.2)

- Od 1.4.2 je aplikace pro iPhone nativní (SwiftUI). V **iOS 26** se kreslí v *Liquid Glass* od Applu; v iOS 17–18 v matném skle. Instalujte `…-iOS-unsigned.ipa` přes Sideloadly jako dřív – vaše spárovaná PC zůstanou.
- **Nastavení → Design** volí vzhled (automaticky, Liquid Glass, matné sklo, plné karty), čiré nebo běžné sklo, barvu zvýraznění, pozadí (polární záře, přechod, obrázek hry, jednobarevné), tmavý/světlý režim a vibrace. **Pokročilé** rozbalí zaoblení rohů, rozestupy, přeměny, panel záložek a stavový panel (iOS 26), obrázky, kroužek nebo proužek, interval obnovování, velikost protokolu, *před zastavením se zeptat*. Doporučené hodnoty jsou označené.
- Ikona aplikace se řídí plochou: světlá, tmavá, tónovaná a v iOS 26 čiré nebo tónované sklo. iPhony starší než iOS 17 mohou používat klasické sestavení ve Flutteru (`…-iOS-Flutter-classic.ipa` v ZIPu All-Files verze v2.4.9, poslední takové).

## Aplikace pro iPhone s každou podrobností a novým vzhledem (2.0.5)

- **Každá karta jde otevřít:** herní doba, achievementy, Free Packages, knihovna, celkové hodiny, nástražný drát i akce na Steamu teď mají každá vlastní stránku. Stejně tak každá hra, s cenou, dobou dohrání, ProtonDB a achievementy. Tajné zůstávají zakryté, dokud na ně neklepnete. Aplikace pro Android má stejné stránky.
- **Nový vzhled pro iOS 27:** obaly se zdola plní barvou, dokud není cíl dosažen, velká čísla řeknou na první pohled, co se děje, a karty i tlačítka jsou z Liquid Glass. Starší iPhony od iOS 17 dostanou mléčné sklo.
- **I mimo aplikaci:** živá aktivita na zamčené obrazovce a v Dynamic Islandu, widgety, přepínače v Ovládacím centru, Siri a Zkratky i vibrace. Všechno lze v nastavení vypnout nebo upravit.
- **Upřímná poznámka:** při instalaci přes Sideloadly budou widgety pravděpodobně místo čísel ukazovat jen nápovědu, protože nepodepsanému souboru chybí povolení Applu pro sdílenou složku. Tyto doplňky zatím běžely jen v simulátoru Applu, ne na skutečném iPhonu.

## Aplikace pro iPhone: název, demo a AltStore (2.0.6)

- **Nový název na iPhonu:** aplikace se teď jmenuje *Idle Remote*. Není to oficiální produkt Valve. Program pro PC a aplikace pro Android si své názvy nechávají a vaše spárovaná PC zůstávají.
- **Vyzkoušejte bez PC:** *Vyzkoušet demo* na úvodní obrazovce nebo pod *O aplikaci* otevře každou stránku s vymyšleným PC a vymyšlenými hrami. Pruh to říká, na Steam nic nejde a jedna sekunda se počítá jako jedna minuta.
- **TestFlight a AltStore PAL jsou připravené, ale ještě ne otevřené.** Vyžadují placený účet Apple a kontrolu každé verze Applem. Do té doby instalujte jako dosud přes Sideloadly. AltStore PAL je k dispozici jen v EU, Japonsku a Brazílii.

## Upozornění – přímo z aplikace v telefonu (2.3.7)

- **Android: hned a bez druhé aplikace:** aplikace v telefonu si drží vlastní spojení s PC, doma přímo a na cestách přes vaši vlastní schránku. Android k tomu ukazuje malou tichou zprávu, kterou můžete skrýt. Co se hlásí, si zvolíte.
- **iPhone: připraveno, ne hotovo:** skutečné push zprávy vyžadují placený vývojářský účet Apple a klíč ve vaší vlastní schránce Cloudflare. Do té doby rozhoduje iOS, kdy se aplikace smí podívat, takže se zpráva může opozdit.
- **Zkušební tlačítko:** na PC i v aplikaci v telefonu. Aplikace ntfy zůstává jako další cesta, už ale není potřeba.
- **Pokud používáte schránku:** nastavte ji na PC ještě jednou a zprávy pak dorazí hned i na cestách. Telefony zůstanou spárované.

**Mobilní aplikace hlásí nové verze (4.0.2)**

- **Telefon se ozve, když vyjde nová verze:** oznámení uvádí verzi a jedním řádkem říká, co je nového, v jazyce aplikace. Klepnutím se otevře seznam změn.
- **Žádná nová záplava:** první verze se ohlásí hned, všechno, co vyjde během následujících šesti hodin, přijde společně v jednom oznámení. Jde to i jednou denně, každou zvlášť, nebo vůbec.
- **Android a iPhone:** umí to obě aplikace. Bez push od Applu rozhoduje iOS, kdy se iPhone smí podívat, takže tam může oznámení přijít i o několik hodin později. Aplikace to říká hned vedle přepínače.
- **Verzi najde váš počítač:** aplikace pro počítač ji předá, jakmile jsou soubory hotové, i když se sama právě aktualizovala. Musí v ní být zapnuté hledání aktualizací.

**Upozornění: jedna zpráva místo 29 a uklizenější nastavení (2.9.6)**

- **Jedna zpráva místo 29:** nové balíčky zdarma a dokončené hry se sbírají a dorazí společně, třeba jako „Je tu 29 nových balíčků zdarma 💸“, s prvními názvy pod tím. Nově se započítávají i balíčky, které program přidá sám, jakmile se objeví.
- **Nejdřív co, potom kdy:** stránka oznámení v aplikaci v telefonu se teď ptá v tomto pořadí, o čem chcete vědět a kdy: jakmile je klid, v pevném intervalu, jednou denně, nebo hned. „Kdy“ platí pro všechny telefony tohoto PC a lze ho změnit v telefonu i na PC.
- **Pro milovníky spamu:** každý balíček jako samostatná zpráva stále existuje, jako „Hned, každá zvlášť (hodně zpráv)“. Jen už to není výchozí volba.
- **ntfy se přesunulo dozadu:** tato doplňková aplikace je sbalená a lépe vysvětlená. Na Androidu ji nikdo nepotřebuje, aplikace v telefonu se ozve sama. Pomůže jen na iPhonu, pokud mají zprávy dorazit okamžitě.

## Upozornění do telefonu (1.8.8)

Dorazí do telefonu, i když je aplikace v telefonu zavřená nebo jste mimo domov. Zprávy ukazuje bezplatná aplikace ntfy. Procházejí jejím serverem, který je může číst a vidí internetovou adresu tohoto PC.

1. Nainstalujte si do telefonu bezplatnou aplikaci ntfy (App Store nebo Google Play).
2. Klepněte tam na + a zadejte název kanálu uvedený níže.
3. Pošlete zkoušku.

- **Jak to funguje:** Apple nedovoluje push zprávy aplikacím nainstalovaným přes Sideloadly, a tak zprávy přijímá bezplatná aplikace *ntfy* (iPhone i Android). Zapněte to, jednou zadejte v ntfy soukromý kanál a pošlete zkušební zprávu.
- **Poplach, když PC zmlkne:** když PC zamrzne nebo přijde o proud či internet, telefon po 30 minutách zazvoní (lze nastavit). Poplach leží připravený na serveru a PC ho stále odsouvá, dokud žije.
- **I z telefonu:** aplikace v telefonu mají novou část, která push zprávy zapne, ukáže a zkopíruje kanál a pošle zkušební zprávu.
- **Vy rozhodujete:** ve výchozím stavu vypnuto, protože zprávy procházejí serverem ntfy. Nastavit lze, co se hlásí, hodiny klidu, sbírání, důležitost, denní limit, vlastní server a další, i v serverovém režimu bez okna.
- ntfy.sh povoluje na jednu internetovou adresu a den omezený počet zpráv. Za VPN se o něj dělíte s cizími lidmi. S bezplatným účtem ntfy a jeho tokenem máte vlastní příděl.

## Ranní hlášení (1.9.6)

Krátká zpráva každé ráno: kolik hodin přibylo od poslední, nové hry zdarma, achievementy a chyby. Co jde na telefon přes cizí push server, obsahuje jen čísla, pokud tam nepovolíte názvy her.

- **Každé ráno v telefonu:** kolik hodin přibylo od poslední zprávy a u kterých her, nové hry zdarma, achievementy, chyby a co právě běží. Zpráva dorazí do aplikace v telefonu a při zapnutých push zprávách i přes ntfy.
- **Nic se nepočítá dvakrát:** program si zapamatuje snímek vaší knihovny a druhý den ráno ho porovná. Zastavení, pauzy ani aktualizace mezitím nic nezmění.
- **Z domova odchází jen málo:** přes server ntfy jdou jen čísla. Názvy her se tam dostanou, jen když to sami zapnete.
- **Vy rozhodujete:** čas a dny, co v ní je, kolik názvů, jak pozdě ještě smí přijít, když bylo PC vypnuté, a žádná zpráva, když se nic nestalo. Tlačítko ji ukáže kdykoli.

## Přihlášení ke Steamu telefonem (2.0.3)

Když Free Packages potřebuje nové přihlášení, spustí ho jedno klepnutí v aplikaci v telefonu. PC ukáže QR kód, vy ho naskenujete oficiální aplikací Steam a tam ho potvrdíte. Tímto programem neprojde žádné heslo. Potřebuje šifrované ovládání z telefonu.

- **Začněte v telefonu, skenujte u PC:** když přihlášení ke Steamu vypršelo, aplikace v telefonu ukáže, které PC se ptá. Jedno klepnutí a to PC zobrazí QR kód, vy ho v oficiální aplikaci Steam naskenujete a schválíte a Free Packages pokračují tam, kde se zastavily.
- **Vaše heslo zůstává u Steamu:** tímto programem nikdy neprochází. Odkaz cestuje jen šifrovaným spojením do vašeho telefonu, nikdy přes ntfy a nikdy do protokolu. Potvrzujte jen tehdy, když jste právě sami klepli.
- **Obnovuje se samo:** PC si potvrzené přihlášení uchovává zašifrované pomocí AES-256 a obnovuje ho bez prohlížeče. Lze to vypnout a nastavit i zprávu do telefonu, dobu čekání a název, který Steam ukazuje.
- **Upřímná poznámka:** žádost Steamu o odkaz je vyzkoušená doopravdy. Všechno po potvrzení je zatím vyzkoušené jen na napodobeném Steamu.

## Steam Deck (1.9.2)

Zásuvný modul pro [Decky Loader](https://decky.xyz/) ukazuje stav idlování v herním režimu. Deck se jen dívá a dává příkazy; samotné idlování dál probíhá na PC.

1. **Pořiďte si Decky:** pokud ho ještě nemáte, nainstalujte Decky Loader v režimu plochy.
2. **Stáhněte modul:** ještě v režimu plochy stáhněte z vydání `SteamIdleAutomation-vX.Y.Z-Steam-Deck.zip`. Nerozbalujte ho.
3. **Nainstalujte:** zpátky v herním režimu stiskněte tlačítko **…** → Decky (ikona zástrčky) → ozubené kolo. Pod *General* zapněte *Developer mode* a potom zvolte *Developer → Install Plugin from ZIP File → Browse*.
4. **Spárujte:** na PC zapněte ovládání z telefonu. V modulu zvolte *Prohledat domácí síť* nebo napište adresu, porovnejte otisk s tím na PC a napište kód o 8 znacích.

- **Ukazuje:** herní dobu, achievementy a Free Packages s postupem a zbývajícím časem, právě běžící hry a proč je něco pozastavené. Tečka na ikoně to řekne na první pohled: zelená = běží, žlutá = čeká, šedá = vypnuto, červená = PC není dostupné.
- **Zprávy:** cíl dosažen, všechno hotové, balíčky přidány, zastaveno; další v *Nastavení*, ještě víc možností v *Pokročilém*.
- **Bezpečnost:** stejné šifrování, kontrola certifikátu a jednorázové kódy jako v aplikaci v telefonu. Párování se na Decku ukládá do souboru, který přečte jen uživatel Decku; samotný soubor šifrovaný není. *Nový kód* nebo nové heslo na PC ztracený Deck odřízne.
- **Aktualizace:** Decky moduly ze souboru ZIP samo neaktualizuje. Nový ZIP nainstalujte stejným způsobem; párování zůstane.
- **Upřímná poznámka:** zatím vyzkoušeno bez skutečného Steam Decku. Překvapení čekejte nejspíš u přechodu ovladačem, klávesnice na obrazovce a pohotovosti.

## Na cestách

### Ovládání z telefonu na cestách (bez VPN) (2.1.6)

Dostaňte se k tomuto PC odkudkoli. Telefon a PC se setkají u schránky ve vašem vlastním bezplatném účtu Cloudflare. Cloudflare jen nosí zapečetěné dopisy: jsou zašifrované a klíč má jen toto PC a vaše spárované telefony.

1. Vytvořte si u Cloudflare bezplatný účet (nebo použijte ten, který máte).
2. Otevřete stránku tokenu. Všechno je už vyplněné: „Continue to summary“, potom „Create Token“ a zkopírujte ho.
3. Vložte ho sem a nastavte. Program token použije jednou a neuchovává ho.
4. Potom spárujte telefon QR kódem. Jednou stačí, pro doma i na cesty.

- **Ke svému PC odkudkoli:** telefon a PC se setkávají v malé schránce ve vašem vlastním bezplatném účtu Cloudflare. Nastavíte ji jednou několika kliknutími v Nastavení, skupina Ovládání z telefonu. Aplikace v telefonu se cestu naučí samy, až je příště otevřete doma, bez nového QR kódu. Doma mluví s PC dál přímo.
- **Nikdo nečte s vámi:** každá zpráva se zapečetí pomocí AES-256, než opustí PC nebo telefon. Cloudflare jen nosí zavřené obálky. Ve vašem routeru se neotevírá žádný port a vy rozhodujete, jestli telefon na cestách smí ovládat, přihlašovat se ke Steamu a vidět protokol, nebo se jen dívat.
- **Vyzkoušeno na skutečném iPhonu:** cesta přes Cloudflare funguje na mobilních datech, dokonce i když má PC i telefon každý vlastní VPN (Proton VPN). VPN může zůstat zapnutá na obou zařízeních.
- **Jedna karta místo dvou:** Wi-Fi doma a Cloudflare na cestách teď stojí pohromadě, s jednodušším vysvětlením. Jakmile je schránka nastavená, kroky jejího nastavení zmizí.
- **Adresa zůstává:** adresa v QR kódu se pamatuje. Jiná se použije až po vašem potvrzení. Už spárovaných telefonů se to netýká.
- **Kudy to právě jde?** Karta ukazuje, jestli je váš telefon teď připojený přes Wi-Fi, Tailscale nebo Cloudflare, nebo kdy tu byl naposledy. Ve všech třech oknech na PC.
- Obvykle to necháte, jak to je. Jiná adresa je potřeba jen pro Tailscale nebo druhou síť a program se před změnou zeptá. Cloudflare v tomto seznamu není, protože tuhle cestu telefon najde sám. (2.2.3)

### Spárujte telefon odkudkoli (2.7.2)

- **Domácí síť není potřeba:** *Nastavení → Ovládání z telefonu → Doma i na cestách* ukáže QR kód. Naskenujte ho aplikací v telefonu, přes mobilní data, v jiné Wi-Fi nebo se zapnutou VPN. Dosud musel být telefon jednou ve stejné Wi-Fi.
- **Pozvánka, ne univerzální klíč:** QR kód pustí dovnitř jeden telefon, na 10 minut, a nic jiného neumí. Obě čísla lze nastavit. Společný párovací kód v něm není. Telefon hned dostane vlastní klíč, takže mu můžete dát práva a odhlásit ho jako každý jiný.
- **VPN se nazývá pravým jménem:** když PC neodpovídá a je zapnutá VPN, aplikace v telefonu to teď řekne a poradí, co pomůže, místo pouhého „nedostupné“.
- **Co je potřeba:** schránka ve vašem vlastním účtu Cloudflare. PC vám řekne, pokud je vaše příliš stará a je třeba ji jednou nastavit znovu.

### Telefon může přivést další telefon (2.8.8)

- **Nikdo nemusí být u PC:** telefon, který je správcem, ukáže QR kód pod *Spravovat telefony → Spárovat další telefon*. Druhý telefon ho naskenuje, nebo mu ho pošlete jako odkaz. Funguje to odkudkoli přes vaši vlastní schránku Cloudflare.
- **Vy rozhodujete, co nový telefon smí:** jen se dívat, nebo ovládat, jak dlouho QR kód platí a kolik telefonů pustí dovnitř. Správce z něj nikdy neudělá; to nastavíte potom v seznamu. Když zvoucí telefon přijde o práva správce, jeho QR kód okamžitě přestane platit.
- **Co je potřeba:** tato verze na PC a v telefonu správce a schránka. Nový telefon potřebuje verzi 2.7.2 nebo novější.

### Seznam telefonů: jak stará je bezpečnostní aktualizace Androidu? (2.9.4)

- **Skutečné stáří telefonu s Androidem:** Pixely i po velkých aktualizacích hlásí pořád jen „Android 17“. Seznam spárovaných telefonů na PC teď ukazuje i datum aktualizace zabezpečení. Aplikace v telefonu ho posílá jen vašemu PC, a to znovu po každé aktualizaci.
- **Opožděné telefony jsou vidět:** když je aktualizace starší než 90 dní, objeví se vedle ní ⚠. Počet dní lze nastavit („Označit aktualizace zabezpečení starší než tolik dní“) a datum lze vypnout („Ukazovat u telefonů s Androidem datum aktualizace zabezpečení“), obojí pod *Ovládání z telefonu → Pokročilé*. Tuto verzi potřebuje i aplikace v telefonu.

### Druhá cesta: Tailscale (VPN)

Nainstalujte [Tailscale](https://tailscale.com/) na PC i do telefonu a použijte adresu označenou *Tailscale* (100.x.x.x). Neotevírejte v routeru žádný port.

**Proton VPN a spol. tady nepomohou:** vedou telefon do internetu, ne k vašim vlastním zařízením, a v Androidu běží vždy jen jedna VPN. Tailscale (pro soukromé použití zdarma) spojí vaše vlastní zařízení přímo a šifrovaně.

Vývojáři: API popisuje [`docs/REMOTE_API.md`](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/REMOTE_API.md).

## Malá oslava, když vaše celková herní doba dosáhne cíle, na PC i v telefonu (3.0.7)

- **20 000 hodin bude jen jednou:** když vaše celková herní doba dosáhne cíle, PC i aplikace v telefonu to oznámí. Každý cíl se slaví přesně jednou, i po restartu. Pokud jste ho překonali nejvýš 7 dní před touto aktualizací, oslava se dožene.
- **Nepřekáží:** malé oznámení s tlačítkem „Zobrazit obrázek“, nic víc. Počká, když sami hrajete, a v noci až do rána.
- **Obrázek ke sdílení:** vaše hodiny, dny bez přestávky, datum a počet her, na šířku, čtvercový nebo na výšku. Na PC ho uložíte nebo zkopírujete, v telefonu ho nasdílíte. Dokud to neuděláte, zůstává ve vašem zařízení. Všechny dosažené cíle najdete pod *Dosažené cíle*.
