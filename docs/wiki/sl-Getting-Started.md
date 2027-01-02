# Prvi koraki

## Prvi zagon v 4 korakih

1. **Zaženite Steam** in se prijavite.
2. **Zaženite Steam Idle Automation.** Vaš račun se najde samodejno (`loginusers.vdf`), knjižnica pa se naloži iz Steamovega lokalnega predpomnilnika – ključ API ni potreben.
3. **Preizkus:** kliknite **Preizkus (2 min)**. Na Steamovem seznamu prijateljev bi moralo zdaj pisati, da igrate Spacewar (AppID 480, Valvova brezplačna preizkusna igra). Če piše, vse deluje.
4. **Zagon:** izberite ⏱ **Čas igranja** ali 🏆 **Dosežki** in kliknite **▶ Zaženi**.

Okno lahko zaprete kadar koli. Igre, ki tečejo, se ustavijo čisto, naslednji zagon pa nadaljuje tam, kjer ste končali.

## Pomočnik za nastavitev: korak za korakom skozi najpomembnejše nastavitve (2.9.1)

- **Ob prvem zagonu** vpraša po eno stvar naenkrat, v devetih kratkih korakih: jezik, račun Steam, čas igranja, videz, telefon, UI, slike in kaj naredi zapiranje okna. Dobri predlogi so že izbrani ali označeni s »priporočeno«.
- **Nič ni obvezno:** »Preskoči« ga kadar koli zapre, vse pa je mogoče pozneje spremeniti v nastavitvah. Kdor program že uporablja, ga ne zmoti. Kadar koli ga spet najdete v nastavitvah pod »Splošno«.

## Zavihki

| Zavihek | Kaj je tam |
|---|---|
| 📊 Pregled | seznama za čas igranja in dosežke, napredek, preostali čas, zagon/ustavitev |
| 🎁 Brezplačni paketi | iskanje in prevzem brezplačnih paketov, seznam želja, ključi |
| ⚙ Nastavitve | vse, kar je nastavljivo, in orodja (shranjene igre, prostor na disku, zbirke …) |
| 📜 Dnevnik | kaj program pravkar počne, datoteka dnevnika, omejitve dnevnika |

## S ključem API ali brez?

| | brez ključa (lokalno) | s ključem *(priporočeno)* |
|---|---|---|
| Namestitev | brez | brezplačen ključ, 1 minuta |
| Zasebni profil | deluje | *Game details* mora biti javno |
| Časi igranja | tisti, ki so sinhronizirani na tem računalniku | natančni časi igranja iz oblaka z vseh računalnikov |
| Števila dosežkov | samo igre, ki jih ima Steam v predpomnilniku | vsaka igra, takoj |
| Idlanje / odklepanje | enako | enako |

**Kako do ključa:** odprite <https://steamcommunity.com/dev/apikey>, prijavite se, kot domeno vtipkajte `localhost`, obkljukajte polje in kliknite **Register**. Ključ z 32 znaki kopirajte v *Nastavitve → Ključ API* in kliknite **Shrani**. Vaš 17-mestni SteamID64 se izpolni sam.

> 🔐 S ključem ravnajte kot z geslom: nikoli ga ne objavite v klepetu ali na posnetku zaslona.

## Dobre prve nastavitve

- **Ciljni čas igranja:** koliko ur naj doseže vsaka igra (npr. 26). Igre, ki jih že imajo več, se preskočijo.
- **Iger hkrati:** do 30 (Steam dovoli 32 na račun; program 2 pusti prosti za vas).
- **Seznam izjem:** igre z zaščito proti goljufanju pustite na njem.

Podrobnosti o vsakem polju: [Seznam nastavitev](sl-Settings-Reference).

## Živi vozel na pregledu (4.0.0)

- **En pogled pove, kaj teče:** vsaka zagnana igra je svetlobna točka, ki potuje po jeklenih žicah, oranžna za ure in modra za dosežke. Zelena točka je na poti, medtem ko se dodajajo brezplačni paketi. Dokler kaj teče, se v prostoru ziba tudi sam vozel; ko nič ne teče, miruje kot hladno jeklo in ne porablja računske moči.
- **Novosti kot svetloba:** vsak nov dosežek enkrat pošlje skozi ves vozel moder obroč svetlobe, vsak nov brezplačni paket zelenega.
- **Vaša izbira:** v nastavitvah pod »Oblika« se vozel lahko premika, miruje ali je izklopljen. V majhnem oknu se preseli v ploščico »Zdaj teče«, zato seznam ne izgubi nobene vrstice.

## Novo okno teče gladko (2.0.7)

- **Videzi in strani:** nov videz okna ne zamrzne več. Kar vidite, se spremeni takoj, ostalo sledi. Strani in meniji se odprejo brez počasne animacije, velike skupine nastavitev pa se gradijo postopoma.
- **Tekoča luč:** počasen komet zdaj drsi enakomerno, namesto da bi se premikal sunkovito.
- **Seznami:** vse tekoče igre so zelene. Klik na prazen prostor počisti oznako, oznaka pa ostane na svoji igri, ko se seznam podaljša ali skrajša. Enter odpre označeno igro, meni igre pove, kdaj manjka licenca, kopiranje AppID pa je potrjeno.
