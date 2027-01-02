# Ofte stillede spørgsmål og fejlfinding

## Spørgsmål

**Kan jeg blive udelukket?**
Ja, det kan ske. Afsnit 4 i [Steam-abonnentaftalen](https://store.steampowered.com/subscriber_agreement/) forbyder automatiserede programmer og nævner forfalsket spilletid som eksempel. Valve kan derfor begrænse eller lukke en konto, også uden varsel. Enkelte spil kan desuden have deres egne regler. Brug derfor kun programmet med **din egen** konto og **aldrig med spil, der har anti-cheat-beskyttelse**: Dér kan det føre til en udelukkelse. Oplåsning af præstationer er slået fra som standard.

**Skal spillet være installeret?**
Nej. Kun *ét* installeret spil er nyttigt, fordi dets `steam_api64.dll` lånes – og selv det er ikke nødvendigt siden 0.7.3 (Steams egen `steamclient64.dll`).

**Kan jeg spille normalt imens?**
Ja. Siden 0.7.2 holder idlingen pause, mens du selv spiller. Steam kan vise det idlede spil som »spiller« for venner. Siden 1.5.2 også, mens du spiller på en anden enhed, f.eks. et Steam Deck.

**Kan jeg bruge flere Steam-konti?**
Ja, siden 1.5.9: *Indstillinger → Steam-konti* skifter mellem konti, Steam allerede husker, uden adgangskode. Kun én konto er logget på ad gangen, så kun én idler ad gangen.

**Hvorfor 30 spil og ikke flere?**
Steam tillader 32 på én gang pr. konto. 30 giver dig plads.

**Skal pc'en blive ved med at være tændt?**
Ja, spilletid tæller kun, mens programmet kører. Stop og fortsæt når som helst – fremskridtet er gemt.

**Flutter-programmet til pc'en er slut**
Dets sidste version er v2.2.8 og kan stadig fås på [en side for sig selv](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). En installeret kopi virker fortsat, men får ikke flere opdateringer. Indstillinger og fremskridt er fælles: Installér programmet fra denne udgivelse, og fortsæt. Telefonapps bliver og følger med hver udgivelse.

**Hvor blev programmet af, da jeg lukkede det?**
Med *Vinduets X-knap: Kør videre ved siden af uret* idler det videre og sidder som et lille ikon i meddelelsesområdet nederst til højre på proceslinjen (måske bag ^-pilen). Klik på det for oversigten, og brug menuen til at åbne vinduet igen eller *Afslut*. Det ændres under *Indstillinger → Ekstra*.

**Jeg har fundet en fejl / et sikkerhedsproblem.**
Fejl: Skriv til os, se [Hjælp og kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/da/SUPPORT.md). Sikkerhedsproblemer: Meld dem privat, se [sikkerhedspolitikken](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/da/SECURITY.md).

**Kan jeg spørge Claude, ChatGPT eller en anden AI om fremskridtet?**
Ja: *Indstillinger → AI-assistenter (MCP)*, se [AI-assistenter](da-AI-Assistants).

**Hvilke sprog taler programmet?**
Python-programmet taler 17: engelsk, tysk, fransk, spansk, italiensk, portugisisk (Brasilien), nederlandsk, polsk, russisk, ukrainsk, tyrkisk, japansk, kinesisk (forenklet og traditionelt), koreansk, arabisk og hindi (1.4.0). Med *Indstillinger → Sprog: Auto / System* følger det Windows' visningssprog og bruger engelsk, hvis det sprog mangler. En ændring gælder efter en genstart. **Skift mening når som helst:** Under »Indstillinger → Sprog → Administrer sprog« henter du flere sprog med ét klik eller fjerner dem, du ikke har brug for, uden et nyt installationsprogram og uden en administrator. Et sprog, der er valgt, men mangler, hentes af sig selv; det kan slås fra. (3.6.0) **35 sprog i stedet for 17:** Programmet taler nu også Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Det gør apps til Android og iPhone og browserudvidelsen også, og hvert sprog har sin egen README. (3.6.3) **Læg den ind, og den er der:** Læg en sprogfil i `languages` eller en skrifttype i `fonts`, og du kan vælge den efter næste start. Slet den, og den er væk. Intet andet skal ændres. (3.6.5)

## Problemer

| Problem | Løsning |
|---|---|
| To Live Activities på iPhone, og den ene er frosset | Åbn appen én gang, så forsvinder den gamle. (3.9.9) |
| Køb manglende kort: pris ukendt | Pc’en læser nu lidt efter lidt priserne på alle sæt, der passer, uanset om telefonen er åben. Den spørger langsomt nok til Steam, så en lang liste tager nogle timer. Efter en genstart fortsætter den, hvor den slap. (3.9.8) |
| Vinduet kan ikke flyttes, efter at en skærm blev tændt | Det kommer af sig selv tilbage efter cirka tre sekunder. Hvis ikke: Esc, og så Windows + venstre piletast. (3.9.4) |
| Vinduet dækker hele skærmen | **Forlad fuld skærm** – Tilbage til vinduet: denne knap, F11, Esc, et dobbeltklik på titellinjen, eller træk i titellinjen. (3.7.7) |
| Testen viser intet i Steam | Kører Steam, og er du logget på? Samme Windows-bruger? Kig på fanen 📜 Log. |
| »Steam init failed« (afslutningskode 3) | Steam kører ikke, eller dette spil afviser det (nogle spil). Det springes over. |
| »DLL problem« (afslutningskode 2) | Steams `steamclient64.dll` blev ikke fundet → kontrollér Steam-mappen i Indstillinger, eller sæt `steam_library` til `game`, og installér et hvilket som helst lille Steam-spil. |
| Kun ~600 spil i stedet for alle | Opdater til 0.5.4+ (Steams nye appinfo-dele). Tilføj en API-nøgle for fuld nøjagtighed. |
| Spilletiderne ser for høje ud | Kun visningen – rettet i 0.7.9. Steams eget tal er rigtigt. |
| Gratispakker: »rate limited« | Steams grænse (≈30 pr. 90 min). Programmet venter af sig selv. |
| Gratispakker: HTTP 403 | Pakken er spærret for din konto/region; den springes over. Hvis *alle* mislykkes: log på igen. |
| Loginvinduet lukker med det samme | Opdatering af Edge/Chrome; prøv igen, eller brug en anden browser. |
| Vinduet fryser ved *Søg efter opdateringer* (Python, 1.2.5–1.4.3) | Rettet i 1.4.4. Installér 1.4.4 én gang med Windows-installationsprogrammet fra udgivelsessiden (ikke via opdateringsvinduet). |
| Kontrollen af Steam-profilen begynder forfra ved mit bibliotek igen og igen | Rettet i 1.4.6: Svarene er friske i mindst 7 dage. *Temaer og indstillinger → Cache og Steam-katalog* ③ viser begge trin. |
| Antallet af præstationer er for højt under en kørsel (Python, til og med 2.1.7) | Rettet i 2.1.8. Det forkerte tal blev kun vist, der blev ikke låst noget ekstra op. |
| Cachen »App details« har kun nogle få dusin poster | Normalt: Den fyldes kun efter behov ved hentning af gratispakker, for apps, som Steam-kataloget ikke kan svare på. |
| Telefonen kan ikke få forbindelse | Samme wi-fi? Tilladt i firewallen? Fjernbetjeningen slået til? Rigtig adresse (ikke 127.0.0.1)? På farten: *På farten: via Cloudflare (uden VPN)* / Tailscale. |
| Browseren advarer om certifikatet | Forventet (hjemmelavet certifikat). Fortsæt én gang. |
| Defender / SmartScreen / antivirus advarer (»Trojan«, »Wacatac«) | En falsk alarm: Programmet er ikke kodesigneret og er pakket med PyInstaller. Download kun fra den officielle udgivelsesside, og sammenlign den SHA-256, der vises dér. Vælg så *Tillad* i Windows Sikkerhed, og meld det på [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: »appen er beskadiget« | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Logge

Fanen 📜 Log → *Åbn logfil*. Sæt niveauet til *Alt* (`debug_log_level: all`) for at se hvert trin. Hemmeligheder skjules automatisk, så du kan sende uddrag af loggen med, se [Hjælp og kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/da/SUPPORT.md).
