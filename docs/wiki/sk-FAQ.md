# Časté otázky a riešenie problémov

## Otázky

**Môžem dostať ban?**
Samotné idlovanie je to isté, čo Steam vidí, keď hra beží na pozadí. VAC od Valve je proti podvádzaniu v hrách pre viac hráčov – preto sú hry s anti-cheatom predvolene vylúčené. Odomykanie achievementov môže porušovať pravidlá jednotlivých hier. Používajte to len s vlastným účtom a na vlastné riziko.

**Musí byť hra nainštalovaná?**
Nie. Hodí sa len *jedna* nainštalovaná hra, lebo sa z nej požičia `steam_api64.dll` – a ani to už od verzie 0.7.3 netreba (použije sa `steamclient64.dll` samotného Steamu).

**Môžem medzitým normálne hrať?**
Áno. Od verzie 0.7.2 sa idlovanie pozastaví, kým sami hráte. Steam môže priateľom ukazovať idlovanú hru ako hranú. Od verzie 1.5.2 aj vtedy, keď hráte na inom zariadení, napr. na Steam Decku.

**Môžem používať viac účtov Steam?**
Áno, od verzie 1.5.9: *Nastavenia → Účty Steam* prepína medzi účtami, ktoré si Steam už pamätá, bez hesla. Naraz je prihlásený len jeden účet, takže naraz idluje len jeden.

**Prečo 30 hier a nie viac?**
Steam dovoľuje 32 naraz na účet. 30 necháva miesto pre vás.

**Musí PC zostať zapnutý?**
Áno, herný čas sa počíta, len kým program beží. Zastavte a pokračujte kedykoľvek – postup sa ukladá.

**Program vo Flutteri pre PC skončil**
Jeho posledná verzia je v2.2.8 a zostáva dostupná na [vlastnej stránke](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Nainštalovaná kópia funguje ďalej, ale už nedostáva aktualizácie. Nastavenia a postup sú spoločné: nainštalujte program z tohto vydania a pokračujte. Aplikácie v telefóne zostávajú a prichádzajú s každým vydaním.

**Kam sa program podel, keď som ho zatvoril?**
Pri voľbe *Krížik okna: Nechať bežať vedľa hodín* idluje ďalej a sedí ako malá ikona v oblasti oznámení vpravo dole na paneli úloh (možno za šípkou ^). Kliknutie ukáže prehľad, cez ponuku okno znova otvoríte alebo zvolíte *Ukončiť*. Zmeníte to v *Nastavenia → Extra*.

**Našla sa chyba / bezpečnostný problém.**
Chyby: napíšte nám, pozrite [Pomoc a kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/sk/SUPPORT.md). Bezpečnostné problémy: nahláste ich súkromne, pozrite [bezpečnostné zásady](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/sk/SECURITY.md).

**Môžem sa na postup opýtať Claude, ChatGPT alebo inej AI?**
Áno: *Nastavenia → Asistenti AI (MCP)*, pozrite [Asistenti AI](sk-AI-Assistants).

**Akými jazykmi program hovorí?**
Program v Pythone hovorí 17 jazykmi: angličtina, nemčina, francúzština, španielčina, taliančina, portugalčina (Brazília), holandčina, poľština, ruština, ukrajinčina, turečtina, japončina, čínština (zjednodušená a tradičná), kórejčina, arabčina a hindčina (1.4.0). S *Nastavenia → Jazyk: Automaticky / Systém* sa riadi jazykom Windows, a ak ten chýba, použije angličtinu. Zmena platí po reštarte. **Rozmyslite si to kedykoľvek:** v časti „Nastavenia → Jazyky → Spravovať jazyky“ stiahnete ďalšie jazyky jedným kliknutím alebo odstránite tie, ktoré nepotrebujete, bez nového Setupu a bez správcu. Jazyk, ktorý je zvolený, ale chýba, sa stiahne sám; dá sa to vypnúť. (3.6.0) **40 jazykov namiesto 17:** program teraz hovorí aj jazykmi Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Rovnako aplikácie pre Android a iPhone aj rozšírenie prehliadača a každý jazyk má vlastné README. (3.6.3) **Vložte a je tam:** dajte jazykový súbor do `languages` alebo písmo do `fonts` a po ďalšom štarte si ho môžete vybrať. Zmažte ho a je preč. Nič iné netreba meniť. (3.6.5)

## Problémy

| Problém | Riešenie |
|---|---|
| Dve živé aktivity na iPhone, a jedna je zamrznutá | Raz otvorte aplikáciu a stará zmizne. (3.9.9) |
| Kúpiť chýbajúce karty: cena neznáma | PC teraz postupne číta ceny všetkých vyhovujúcich sád, či je telefón otvorený, alebo nie. Pýta sa dosť pomaly pre Steam, takže dlhý zoznam trvá niekoľko hodín, a po reštarte pokračuje tam, kde prestal. (3.9.8) |
| Po zapnutí monitora sa okno nedá posunúť | Asi po troch sekundách sa vráti samo. Ak nie: Esc, potom Windows + šípka vľavo. (3.9.4) |
| Okno zakrýva celú obrazovku | **Opustiť celú obrazovku** – Späť do okna: toto tlačidlo, F11, Esc, dvojité kliknutie na titulkovú lištu alebo potiahnutie titulkovej lišty. (3.7.7) |
| Test v Steame nič neukazuje | Beží Steam a je prihlásený? Ten istý používateľ Windows? Pozrite sa na kartu 📜 Protokol. |
| „Steam init failed“ (návratový kód 3) | Steam nebeží alebo ho táto hra odmieta (niektoré hry). Preskočí sa. |
| „DLL problem“ (návratový kód 2) | Nenašiel sa `steamclient64.dll` Steamu → skontrolujte priečinok Steamu v nastaveniach, alebo prepnite `steam_library` na `game` a nainštalujte ľubovoľnú malú hru zo Steamu. |
| Len ~600 hier namiesto všetkých | Aktualizujte na 0.5.4+ (nové rozdelenie appinfo v Steame). Na úplnú presnosť pridajte kľúč API. |
| Herné časy vyzerajú príliš vysoké | Len zobrazenie – opravené v 0.7.9. Vlastné číslo Steamu je správne. |
| Bezplatné balíky: „rate limited“ | Limit Steamu (≈30 za 90 min.). Program počká sám. |
| Bezplatné balíky: HTTP 403 | Balík je pre váš účet/región zablokovaný; preskočí sa. Ak zlyhajú *všetky*: prihláste sa znova. |
| Prihlasovacie okno sa hneď zatvorí | Aktualizácia Edge/Chrome; skúste to znova alebo v inom prehliadači. |
| Okno zamrzne pri *Vyhľadať aktualizácie* (Python, 1.2.5–1.4.3) | Opravené v 1.4.4. Nainštalujte 1.4.4 raz cez Windows Setup zo stránky vydania (nie cez okno aktualizácie). |
| Kontrola profilu Steam začína pri mojej knižnici stále odznova | Opravené v 1.4.6: odpovede zostanú čerstvé aspoň 7 dní. *Motívy a nastavenia → Vyrovnávacia pamäť a katalóg Steamu* ③ ukazuje obe fázy. |
| Počet achievementov je počas behu príliš vysoký (Python, do 2.1.7) | Opravené v 2.1.8. Nesprávne číslo sa len ukazovalo, nič navyše sa neodomklo. |
| Vyrovnávacia pamäť „App details“ má len pár desiatok položiek | Normálne: plní sa len podľa potreby pri získavaní bezplatných balíkov, pre aplikácie, na ktoré katalóg Steamu nevie odpovedať. |
| Telefón sa nevie pripojiť | Rovnaká Wi-Fi? Povolené v bráne firewall? Ovládanie zapnuté? Správna adresa (nie 127.0.0.1)? Na cestách: *Na cestách: cez Cloudflare (bez VPN)* / Tailscale. |
| Prehliadač varuje pred certifikátom | V poriadku (certifikát si program vytvoril sám). Raz pokračujte. |
| Varuje Defender / SmartScreen / antivírus („Trojan“, „Wacatac“) | Falošný poplach: program nemá podpis kódu a je zabalený cez PyInstaller. Sťahujte len z oficiálnej stránky Releases a porovnajte tam uvedené SHA-256. Potom ho v Zabezpečení Windows *povoľte* a nahláste na [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: „aplikácia je poškodená“ | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Protokoly

Karta 📜 Protokol → *Otvoriť súbor protokolu*. Nastavte úroveň na *Všetko* (`debug_log_level: all`) a uvidíte každý krok. Tajomstvá sa skrývajú samy, takže môžete poslať aj výňatky z protokolu, pozrite [Pomoc a kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/sk/SUPPORT.md).
