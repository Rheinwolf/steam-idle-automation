# Prvé kroky

## Prvé spustenie v 4 krokoch

1. **Spustite Steam** a prihláste sa.
2. **Spustite Steam Idle Automation.** Váš účet sa nájde sám (`loginusers.vdf`) a knižnica sa načíta z miestnej vyrovnávacej pamäte Steamu – kľúč API netreba.
3. **Test:** kliknite na **Test (2 min)**. V zozname priateľov na Steame by ste teraz mali vidieť, že hráte „Spacewar“ (AppID 480, bezplatná testovacia hra od Valve). Ak áno, všetko funguje.
4. **Štart:** vyberte ⏱ **Herný čas** alebo 🏆 **Achievementy** a kliknite na **▶ Spustiť**.

Okno môžete kedykoľvek zatvoriť. Bežiace hry sa čisto zastavia a ďalší štart pokračuje tam, kde ste skončili.

## Sprievodca nastavením: krok za krokom cez najdôležitejšie nastavenia (2.9.1)

- **Pri prvom spustení** sa pýta vždy jednu otázku, v deviatich krátkych krokoch: jazyk, účet Steam, herný čas, vzhľad, telefón, AI, obrázky a čo urobí zatvorenie okna. Dobré návrhy sú už vybraté alebo označené „odporúčané“.
- **Nič nie je povinné:** „Preskočiť“ ho kedykoľvek zatvorí a všetko sa dá neskôr zmeniť v nastaveniach. Kto program už používa, toho neobťažuje. Kedykoľvek ho znova nájdete v nastaveniach v časti „Všeobecné“.

## Karty

| Karta | Čo na nej je |
|---|---|
| 📊 Prehľad | zoznamy pre herný čas a achievementy, postup, zostávajúci čas, spustenie a zastavenie |
| 🎁 Bezplatné balíky | hľadanie a získavanie bezplatných balíkov, zoznam želaní, kľúče |
| ⚙ Nastavenia | všetko nastaviteľné a k tomu nástroje (uložené hry, miesto na disku, kolekcie …) |
| 📜 Protokol | čo program práve robí, súbor protokolu, limity protokolu |

## S kľúčom API alebo bez neho?

| | bez kľúča (miestne) | s kľúčom *(odporúčané)* |
|---|---|---|
| Inštalácia | žiadna | bezplatný kľúč, 1 minúta |
| Súkromný profil | funguje | *Podrobnosti hier* musia byť verejné |
| Herné časy | tie, ktoré sú synchronizované na tomto PC | presné herné časy z cloudu zo všetkých PC |
| Počty achievementov | len hry, ktoré má Steam vo vyrovnávacej pamäti | každá hra, hneď |
| Idlovanie / odomykanie | rovnaké | rovnaké |

**Ako získať kľúč:** otvorte <https://steamcommunity.com/dev/apikey>, prihláste sa, ako doménu napíšte `localhost`, zaškrtnite políčko a kliknite na **Register**. Skopírujte 32-znakový kľúč do *Nastavenia → Kľúč API* a kliknite na **Uložiť**. Váš 17-miestny SteamID64 sa vyplní sám.

> 🔐 Zaobchádzajte s kľúčom ako s heslom: nikdy ho nedávajte do chatu ani na snímku obrazovky.

## Dobré prvé nastavenia

- **Cieľový herný čas:** koľko hodín má každá hra dosiahnuť (napr. 26). Hry, ktoré ich už majú viac, sa preskočia.
- **Hry naraz:** až 30 (Steam dovoľuje 32 na účet; program necháva 2 voľné pre vás).
- **Zoznam výnimiek:** nechajte v ňom hry s anti-cheatom.

Podrobnosti ku každému poľu: [Prehľad nastavení](sk-Settings-Reference).

## Živý uzol na prehľade (4.0.0)

- **Jeden pohľad povie, čo beží:** každá bežiaca hra je svetelný bod, ktorý putuje po oceľových drôtoch, oranžový za hodiny a modrý za achievementy. Zelený bod je na ceste, kým sa pridávajú bezplatné balíky. Kým niečo beží, kolíše sa v priestore aj samotný uzol; keď nebeží nič, stojí ako studená oceľ a nespotrebúva žiadny výkon.
- **Novinky ako svetlo:** každý nový achievement pošle celým uzlom raz modrý prstenec svetla, každý nový bezplatný balík zelený.
- **Je to na vás:** v nastaveniach pod „Dizajn“ sa uzol môže hýbať, stáť alebo byť vypnutý. V malom okne sa presťahuje do dlaždice „Práve beží“, takže zoznam nepríde o žiadny riadok.

## Nové okno beží hladko (2.0.7)

- **Vzhľady a stránky:** nový vzhľad už okno nezmrazí. Čo vidíte, sa zmení hneď, zvyšok nasleduje. Stránky a ponuky sa otvárajú bez pomalej animácie a veľké skupiny nastavení sa skladajú kúsok po kúsku.
- **Bežiace svetlo:** pomalá kométa teraz kĺže rovnomerne namiesto trhaného pohybu.
- **Zoznamy:** všetky bežiace hry sú zelené. Kliknutie na prázdne miesto zruší označenie a označenie zostane na svojej hre, aj keď sa zoznam predĺži či skráti. Enter otvorí označenú hru, ponuka hry povie, keď chýba licencia, a skopírovanie AppID sa potvrdí.
