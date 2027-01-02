# Časté otázky a řešení potíží

## Otázky

**Můžu dostat ban?**
Ano, může se to stát. Oddíl 4 [Smlouvy o užívání služby Steam](https://store.steampowered.com/subscriber_agreement/) automatické programy zakazuje a jako příklad uvádí předstíranou herní dobu. Valve proto může účet omezit nebo zrušit, i bez varování. Vlastní pravidla mohou mít i jednotlivé hry. Používejte proto program jen se **svým vlastním** účtem a **nikdy s hrami, které mají ochranu anti-cheat**: tam to může skončit banem. Odemykání achievementů je ve výchozím stavu vypnuté.

**Musí být hra nainstalovaná?**
Ne. Hodí se jen *jedna* nainstalovaná hra, protože si půjčujeme její `steam_api64.dll` – a ani ta už od 0.7.3 není potřeba (stačí vlastní `steamclient64.dll` Steamu).

**Můžu mezitím normálně hrát?**
Ano. Od 0.7.2 se idlování pozastaví, když hrajete sami. Přátelům může Steam idlovanou hru ukazovat jako „hraje“. Od 1.5.2 i tehdy, když hrajete na jiném zařízení, např. na Steam Decku.

**Můžu používat víc účtů Steam?**
Ano, od 1.5.9: *Nastavení → Účty Steam* přepíná mezi účty, které si Steam už pamatuje, bez hesla. Přihlášený je vždy jen jeden účet, takže idluje vždy jen jeden.

**Proč 30 her a ne víc?**
Steam dovolí 32 najednou na účet. 30 nechává místo i vám.

**Musí PC zůstat zapnuté?**
Ano, herní doba se počítá, jen když program běží. Zastavit a pokračovat můžete kdykoli – postup se ukládá.

**Program ve Flutteru pro PC skončil**
Jeho poslední verze je v2.2.8 a zůstává k dispozici na [vlastní stránce](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Nainstalovaná kopie funguje dál, ale aktualizace už nedostane. Nastavení a postup jsou společné: nainstalujte program z tohoto vydání a pokračujte. Aplikace do telefonu zůstávají a přicházejí s každým vydáním.

**Kam program zmizel, když jsem ho zavřel?**
S volbou *Tlačítko X okna: Nechat běžet vedle hodin* idluje dál a sedí jako malá ikona v oznamovací oblasti vpravo dole na hlavním panelu (možná za šipkou ^). Kliknutím otevřete přehled, v nabídce zase okno, nebo *Ukončit*. Změníte to v *Nastavení → Doplňky*.

**Našel jsem chybu / bezpečnostní problém.**
Chyby: napište nám, viz [Pomoc a kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/cs/SUPPORT.md). Bezpečnostní problémy: nahlaste je soukromě, viz [bezpečnostní zásady](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/cs/SECURITY.md).

**Můžu se na postup zeptat Claude, ChatGPT nebo jiné AI?**
Ano: *Nastavení → Asistenti AI (MCP)*, viz [Asistenti AI](cs-AI-Assistants).

**Jakými jazyky program mluví?**
Program v Pythonu mluví 17 jazyky: angličtina, němčina, francouzština, španělština, italština, portugalština (Brazílie), nizozemština, polština, ruština, ukrajinština, turečtina, japonština, čínština (zjednodušená i tradiční), korejština, arabština a hindština (1.4.0). S *Nastavení → Jazyk: Auto / systém* se řídí jazykem zobrazení Windows, a když ten jazyk chybí, použije angličtinu. Změna platí po restartu. **Kdykoli si to rozmyslete:** v „Nastavení → Jazyky → Spravovat jazyky“ si jedním kliknutím stáhnete další jazyky nebo odeberete ty, které nepotřebujete, bez nového instalátoru a bez správce. Vybraný jazyk, který chybí, se stáhne sám; to lze vypnout. (3.6.0) **35 jazyků místo 17:** program teď mluví i Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Stejně tak aplikace pro Android a iPhone a rozšíření do prohlížeče a každý jazyk má vlastní README. (3.6.3) **Hodíte ho tam a je tu:** vložte soubor jazyka do `languages` nebo písmo do `fonts` a po dalším startu si ho můžete vybrat. Smažte ho a je pryč. Nic dalšího se měnit nemusí. (3.6.5)

## Potíže

| Potíž | Řešení |
|---|---|
| Dvě živé aktivity na iPhonu, jedna je zamrzlá | Otevřete jednou aplikaci a stará zmizí. (3.9.9) |
| Koupit chybějící karty: cena neznámá | Počítač teď postupně načítá ceny všech vyhovujících sad, ať je telefon otevřený, nebo ne. Ptá se Steamu dost pomalu, takže dlouhý seznam trvá několik hodin. Po restartu pokračuje tam, kde skončil. (3.9.8) |
| Po zapnutí monitoru nejde oknem pohnout | Asi po třech sekundách se samo vrátí. Pokud ne: Esc a potom Windows + šipka vlevo. (3.9.4) |
| Okno zakrývá celou obrazovku | **Opustit celou obrazovku** – zpátky do okna: toto tlačítko, F11, Esc, dvojklik na titulkový pruh nebo titulkový pruh odtáhněte. (3.7.7) |
| Zkouška ve Steamu nic neukazuje | Běží Steam a je přihlášený? Stejný uživatel Windows? Podívejte se na záložku 📜 Protokol. |
| „Start přes Steam selhal“ (návratový kód 3) | Steam neběží, nebo to tato hra odmítá (některé hry). Přeskočí se. |
| „Potíž s DLL“ (návratový kód 2) | Nenašel se `steamclient64.dll` Steamu → zkontrolujte složku Steamu v Nastavení, nebo přepněte `steam_library` na `game` a nainstalujte jakoukoli malou hru ze Steamu. |
| Jen asi 600 her místo všech | Aktualizujte na 0.5.4+ (nové části appinfo ve Steamu). Pro úplnou přesnost přidejte klíč API. |
| Herní doby vypadají příliš vysoké | Jen zobrazení – opraveno v 0.7.9. Správné je číslo Steamu. |
| Free Packages: „limit dosažen“ | Limit Steamu (≈30 za 90 min). Program čeká sám. |
| Free Packages: HTTP 403 | Balíček je pro váš účet nebo region zablokovaný; přeskočí se. Když selžou *všechny*: přihlaste se znovu. |
| Přihlašovací okno se hned zavře | Aktualizace Edge nebo Chromu; zkuste to znovu, nebo jiný prohlížeč. |
| Okno zamrzne při *Hledat aktualizace* (Python, 1.2.5–1.4.3) | Opraveno v 1.4.4. Nainstalujte 1.4.4 jednou instalátorem pro Windows ze stránky vydání (ne přes okno aktualizace). |
| Kontrola profilu Steam začíná u mé knihovny pořád dokola od začátku | Opraveno v 1.4.6: odpovědi platí nejméně 7 dní. *Motivy a nastavení → Mezipaměť a katalog Steamu* ③ ukazuje obě fáze. |
| Počet achievementů je během běhu příliš vysoký (Python, do 2.1.7) | Opraveno v 2.1.8. Špatné číslo se jen zobrazovalo, nic navíc se neodemklo. |
| Mezipaměť „Podrobnosti aplikací“ má jen pár desítek záznamů | To je v pořádku: plní se jen podle potřeby při přidávání balíčků zdarma, a to u aplikací, na které katalog Steamu nezná odpověď. |
| Telefon se nemůže připojit | Stejná Wi-Fi? Firewall to dovolí? Ovládání zapnuté? Správná adresa (ne 127.0.0.1)? Na cestách: *Na cestách: přes Cloudflare (bez VPN)* / Tailscale. |
| Prohlížeč varuje před certifikátem | Očekávané (vlastnoručně vyrobený certifikát). Jednou pokračujte. |
| Defender / SmartScreen / antivirus varuje („Trojan“, „Wacatac“) | Falešný poplach: program nemá podpis kódu a je zabalený přes PyInstaller. Stahujte jen z oficiální stránky Releases a porovnejte tam uvedený SHA-256. Potom ho v Zabezpečení Windows *povolte* a nahlaste na [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: „aplikace je poškozená“ | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Protokoly

Záložka 📜 Protokol → *Otevřít soubor protokolu*. Nastavte úroveň *Všechno* (`debug_log_level: all`) a uvidíte každý krok. Tajné údaje se skrývají samy, takže můžete výňatky z protokolu přiložit, viz [Pomoc a kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/cs/SUPPORT.md).
