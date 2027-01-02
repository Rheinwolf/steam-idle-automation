# První kroky

## První spuštění ve 4 krocích

1. **Spusťte Steam** a přihlaste se.
2. **Spusťte Steam Idle Automation.** Váš účet se najde sám (`loginusers.vdf`) a knihovna se načte z místní mezipaměti Steamu – klíč API není potřeba.
3. **Zkouška:** klikněte na **Test (2 min)**. V seznamu přátel na Steamu byste teď měli vidět „Hraje Spacewar“ (AppID 480, zkušební hra zdarma od Valve). Když ano, všechno funguje.
4. **Spuštění:** vyberte ⏱ **Herní dobu** nebo 🏆 **Achievementy** a klikněte na **▶ Spustit**.

Okno můžete kdykoli zavřít. Běžící hry se čistě zastaví a příští start pokračuje tam, kde jste skončili.

## Průvodce nastavením: krok za krokem nejdůležitějšími volbami (2.9.1)

- **Při prvním startu** položí vždy jednu otázku, v devíti krátkých krocích: jazyk, účet Steam, herní doba, vzhled, telefon, AI, obrázky a co dělá zavření okna. Dobré návrhy jsou už vybrané nebo označené „doporučeno“.
- **Nic není povinné:** „Přeskočit“ ho kdykoli zavře a všechno lze později změnit v nastavení. Kdo už program používá, toho neobtěžuje. Kdykoli ho znovu najdete v nastavení pod „Obecné“.

## Záložky

| Záložka | Co tam je |
|---|---|
| 📊 Přehled | seznamy pro Herní dobu a Achievementy, postup, zbývající čas, spuštění/zastavení |
| 🎁 Free Packages | hledání a přidávání balíčků zdarma, seznam přání, klíče |
| ⚙ Nastavení | všechno, co lze upravit, a k tomu nástroje (uložené hry, místo na disku, kolekce …) |
| 📜 Protokol | co program právě dělá, soubor protokolu, limity protokolu |

## S klíčem API, nebo bez něj?

| | bez klíče (místně) | s klíčem *(doporučeno)* |
|---|---|---|
| Instalátor | žádná | klíč zdarma, 1 minuta |
| Soukromý profil | funguje | *Podrobnosti o hrách* musí být veřejné |
| Herní doby | ty, které jsou synchronizované na tomto PC | přesné herní doby z cloudu ze všech PC |
| Počty achievementů | jen hry, které má Steam v mezipaměti | každá hra, hned |
| Idlování / odemykání | stejné | stejné |

**Jak získat klíč:** otevřete <https://steamcommunity.com/dev/apikey>, přihlaste se, jako doménu napište `localhost`, zaškrtněte políčko a klikněte na **Register**. Klíč o 32 znacích zkopírujte do *Nastavení → Klíč API* a klikněte na **Uložit**. Vaše 17místné SteamID64 se doplní samo.

> 🔐 Zacházejte s klíčem jako s heslem: nikdy ho nedávejte do chatu ani na screenshot.

## Dobrá první nastavení

- **Cílová herní doba:** kolik hodin má každá hra dosáhnout (např. 26). Hry, které už jsou nad ní, se přeskočí.
- **Hry najednou:** až 30 (Steam dovolí 32 na účet; program vám 2 nechává volné).
- **Seznam vyloučených:** hry s ochranou proti podvádění v něm nechte.

Podrobnosti ke každému poli: [Přehled nastavení](cs-Settings-Reference).

## Živý uzel na přehledu (4.0.0)

- **Jediný pohled ukáže, co běží:** každá běžící hra je světelný bod, který putuje po ocelových drátech, oranžový pro hodiny a modrý pro achievementy. Zelený bod je na cestě, dokud se přidávají balíčky zdarma. Dokud něco běží, pohupuje se v prostoru i samotný uzel; když neběží nic, stojí jako studená ocel a nespotřebuje žádný výpočetní výkon.
- **Novinky jako světlo:** každý nový achievement pošle celým uzlem modrý prstenec světla, každý nový balíček zdarma zelený.
- **Volba je na tobě:** v nastavení pod „Design“ se uzel může hýbat, stát nebo být úplně vypnutý. V malém okně se přesune na dlaždici „Právě běží“, takže seznam nepřijde o žádný řádek.

## Nové okno běží plynule (2.0.7)

- **Vzhledy a stránky:** nový vzhled už nezmrazí okno. Co vidíte, se změní hned, zbytek následuje. Stránky a nabídky se otevírají bez pomalé animace a velké skupiny nastavení se skládají postupně.
- **Běžící světlo:** pomalá kometa teď klouže rovnoměrně, místo aby sebou škubala.
- **Seznamy:** všechny běžící hry jsou zelené. Kliknutí do prázdna zruší označení a označení zůstává u své hry, i když se seznam zkrátí nebo prodlouží. Enter otevře označenou hru, nabídka hry řekne, když chybí licence, a zkopírování AppID se potvrdí.
