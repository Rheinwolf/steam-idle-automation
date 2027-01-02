# Kom godt i gang

## Den første start i 4 trin

1. **Start Steam**, og log på.
2. **Start Steam Idle Automation.** Din konto findes automatisk (`loginusers.vdf`), og dit bibliotek indlæses fra Steams lokale cache – ingen API-nøgle nødvendig.
3. **Test:** Klik på **Test (2 min)**. På din venneliste i Steam burde du nu se »Spiller Spacewar« (AppID 480, Valves gratis testspil). Hvis ja, virker alt.
4. **Start:** Vælg ⏱ **Spilletid** eller 🏆 **Præstationer**, og klik på **▶ Start**.

Du kan lukke vinduet når som helst. Kørende spil stopper rent, og næste start fortsætter, hvor du slap.

## Opsætningsassistent: trin for trin gennem de vigtigste indstillinger (2.9.1)

- **Ved den første start** stiller den ét spørgsmål ad gangen i ni korte trin: sprog, Steam-konto, spilletid, udseende, telefon, AI, billeder, og hvad der sker, når vinduet lukkes. Gode forslag er allerede valgt eller mærket »anbefales«.
- **Intet er et krav:** »Spring over« lukker den når som helst, og alt kan ændres senere i indstillingerne. De, der allerede bruger programmet, forstyrres ikke. Du finder den igen når som helst i indstillingerne under »Generelt«.

## Fanerne

| Fane | Hvad der er dér |
|---|---|
| 📊 Oversigt | listerne for Spilletid og Præstationer, fremskridt, resttid, start/stop |
| 🎁 Gratispakker | søg og hent gratispakker, ønskeliste, nøgler |
| ⚙ Indstillinger | alt, der kan indstilles, plus værktøjer (gemte spil, diskplads, samlinger …) |
| 📜 Log | hvad programmet laver lige nu, logfil, grænser for loggen |

## Med eller uden API-nøgle?

| | uden nøgle (lokalt) | med nøgle *(anbefales)* |
|---|---|---|
| Installation | ingen | gratis nøgle, 1 minut |
| Privat profil | virker | *Spildetaljer* skal være offentlige |
| Spilletider | dem, der er synkroniseret på denne pc | præcise spilletider fra skyen fra alle pc'er |
| Antal præstationer | kun spil, Steam har i cachen | hvert spil, på én gang |
| Idling / oplåsning | ens | ens |

**Sådan får du en nøgle:** Åbn <https://steamcommunity.com/dev/apikey>, log på, skriv `localhost` som domæne, sæt hak i feltet, og klik på **Register**. Kopiér nøglen på 32 tegn til *Indstillinger → API-nøgle*, og klik på **Gem**. Dit 17-cifrede SteamID64 udfyldes af sig selv.

> 🔐 Behandl nøglen som en adgangskode: Læg den aldrig i en chat eller på et skærmbillede.

## Gode første indstillinger

- **Målspilletid:** hvor mange timer hvert spil skal nå (f.eks. 26). Spil, der allerede er over, springes over.
- **Spil på én gang:** op til 30 (Steam tillader 32 pr. konto; programmet holder 2 fri til dig).
- **Udelukkelsesliste:** Lad spillene med anti-cheat blive på den.

Detaljer om hvert felt: [Indstillingsoversigt](da-Settings-Reference).

## Levende knude på oversigten (4.0.0)

- **Ét blik viser, hvad der kører:** hvert spil i gang er et lyspunkt, der vandrer langs ståltrådene, orange for timer og blåt for præstationer. Et grønt punkt er på vej, mens gratispakker bliver tilføjet. Så længe noget kører, gynger selve knuden i rummet; kører intet, står den stille som koldt stål og bruger ingen regnekraft.
- **Nyt som lys:** hver ny præstation sender en blå lysring gennem hele knuden, hver ny gratispakke en grøn.
- **Du vælger:** i indstillingerne under „Design“ kan knuden bevæge sig, stå stille eller være slået fra. I et lille vindue rykker den ind i feltet „Kører nu“, så listen ikke mister en eneste række.

## Det nye vindue kører jævnt (2.0.7)

- **Designs og sider:** Et nyt design får ikke længere vinduet til at fryse. Det, du ser, skifter straks, resten følger efter. Sider og menuer åbner uden en langsom animation, og store grupper af indstillinger bygges op lidt efter lidt.
- **Løbelys:** En langsom komet glider nu jævnt i stedet for at bevæge sig i ryk.
- **Lister:** Alle kørende spil er grønne. Et klik på et tomt sted fjerner markeringen, og markeringen bliver på sit spil, når listen bliver kortere eller længere. Enter åbner det markerede spil, spilmenuen siger, når en licens mangler, og kopiering af et AppID bekræftes.
