# Vanlige spørsmål og problemløsing

## Spørsmål

**Kan jeg bli utestengt?**
Ja, det kan skje. Avsnitt 4 i [Steams abonnementsavtale](https://store.steampowered.com/subscriber_agreement/) forbyr automatiserte programmer og nevner forfalsket spilletid som eksempel. Valve kan derfor begrense eller stenge en konto, også uten advarsel. Enkelte spill kan dessuten ha egne regler. Bruk derfor programmet bare med **din egen** konto og **aldri med spill som har antijuksbeskyttelse**: der kan det føre til utestengelse. Opplåsing av prestasjoner er slått av som standard.

**Må spillet være installert?**
Nei. Bare *ett* installert spill er nyttig, fordi dets `steam_api64.dll` lånes – og selv det trengs ikke lenger siden 0.7.3 (Steams egen `steamclient64.dll`).

**Kan jeg spille som vanlig i mellomtiden?**
Ja. Siden 0.7.2 tar idlingen pause mens du spiller selv. Steam kan vise det idlede spillet som «spiller» for venner. Siden 1.5.2 også mens du spiller på en annen enhet, f.eks. en Steam Deck.

**Kan jeg bruke flere Steam-kontoer?**
Ja, siden 1.5.9: *Innstillinger → Steam-kontoer* bytter mellom kontoer Steam allerede husker, uten passord. Bare én konto er logget inn om gangen, så bare én idler om gangen.

**Hvorfor 30 spill og ikke flere?**
Steam tillater 32 samtidig per konto. 30 gir deg litt plass.

**Må PC-en stå på?**
Ja, spilletid teller bare mens programmet kjører. Stopp og fortsett når som helst – fremdriften lagres.

**Flutter-programmet for PC er avsluttet**
Den siste versjonen er v2.2.8 og er fortsatt tilgjengelig på [sin egen side](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). En installert kopi virker videre, men får ikke flere oppdateringer. Innstillinger og fremdrift er felles: installer programmet fra denne utgivelsen og fortsett. Telefonappene blir og følger med i hver utgivelse.

**Hvor ble det av programmet da jeg lukket det?**
Med *X-knappen på vinduet: Fortsett ved siden av klokken* idler det videre og ligger som et lite ikon i systemstatusfeltet nederst til høyre på oppgavelinjen (kanskje bak pilen ^). Klikk på det for oversikten, bruk menyen til å åpne vinduet igjen eller *Avslutt*. Endre det under *Innstillinger → Ekstra*.

**Jeg fant en feil / et sikkerhetsproblem.**
Feil: skriv til oss, se [Hjelp og kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/nb/SUPPORT.md). Sikkerhetsproblemer: meld dem privat, se [sikkerhetsreglene](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/nb/SECURITY.md).

**Kan jeg spørre Claude, ChatGPT eller en annen KI om fremdriften?**
Ja: *Innstillinger → KI-assistenter (MCP)*, se [KI-assistenter](nb-AI-Assistants).

**Hvilke språk snakker programmet?**
Python-programmet snakker 17: engelsk, tysk, fransk, spansk, italiensk, portugisisk (Brasil), nederlandsk, polsk, russisk, ukrainsk, tyrkisk, japansk, kinesisk (forenklet og tradisjonell), koreansk, arabisk og hindi (1.4.0). Med *Innstillinger → Språk: Auto / System* følger det visningsspråket i Windows og bruker engelsk hvis det språket mangler. En endring gjelder etter en omstart. **Ombestem deg når som helst:** Under «Innstillinger → Språk → Behandle språk» henter du flere språk med ett klikk eller fjerner dem du ikke trenger, uten et nytt installasjonsprogram og uten administrator. Et språk som er valgt, men mangler, hentes av seg selv; det kan slås av. (3.6.0) **35 språk i stedet for 17:** Programmet snakker nå også Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Det gjør også appene for Android og iPhone og nettleserutvidelsen, og hvert språk har sin egen README. (3.6.3) **Legg den inn, så er den der:** Legg en språkfil i `languages` eller en skrift i `fonts`, så kan du velge den etter neste start. Slett den, så er den borte. Ikke noe annet må endres. (3.6.5)

## Problemer

| Problem | Løsning |
|---|---|
| To liveaktiviteter på iPhone, og den ene er frosset | Åpne appen én gang, så forsvinner den gamle. (3.9.9) |
| Kjøp kort som mangler: ukjent pris | PC-en leser nå litt etter litt prisene på alle sett som passer, enten telefonen er åpen eller ikke. Den spør sakte nok for Steam, så en lang liste tar noen timer. Etter en omstart fortsetter den der den slapp. (3.9.8) |
| Vinduet kan ikke flyttes etter at en skjerm ble slått på | Det kommer tilbake av seg selv etter omtrent tre sekunder. Hvis ikke: Esc, og deretter Windows + venstre piltast. (3.9.4) |
| Vinduet dekker hele skjermen | **Gå ut av fullskjerm** – tilbake til vinduet: denne knappen, F11, Esc, et dobbeltklikk på tittellinjen, eller dra i tittellinjen. (3.7.7) |
| Testen viser ingenting i Steam | Kjører Steam og er logget inn? Samme Windows-bruker? Se på fanen 📜 Logg. |
| «Steam init failed» (avslutningskode 3) | Steam kjører ikke, eller dette spillet avslår det (noen spill gjør det). Det hoppes over. |
| «DLL problem» (avslutningskode 2) | Steams `steamclient64.dll` ble ikke funnet → kontroller Steam-mappen i innstillingene, eller sett `steam_library` til `game` og installer et lite Steam-spill. |
| Bare ~600 spill i stedet for alle | Oppdater til 0.5.4+ (Steams nye appinfo-deler). Legg til en API-nøkkel for full nøyaktighet. |
| Spilletidene ser for høye ut | Bare visningen – rettet i 0.7.9. Steams eget tall er riktig. |
| Gratispakker: «rate limited» | Steams grense (≈30 per 90 min). Programmet venter av seg selv. |
| Gratispakker: HTTP 403 | Pakken er sperret for kontoen/regionen din; den hoppes over. Mislykkes *alle*: logg inn på nytt. |
| Innloggingsvinduet lukkes med en gang | Edge/Chrome oppdateres; prøv igjen, eller en annen nettleser. |
| Vinduet fryser ved *Se etter oppdateringer* (Python, 1.2.5–1.4.3) | Rettet i 1.4.4. Installer 1.4.4 én gang med installasjonsprogrammet for Windows fra utgivelsessiden (ikke gjennom oppdateringsvinduet). |
| Kontrollen for Steam-profilen begynner forfra ved biblioteket mitt igjen og igjen | Rettet i 1.4.6: svarene holder seg ferske i minst 7 dager. *Temaer og innstillinger → Hurtigbuffer og Steam-katalog* ③ viser begge etappene. |
| For høyt antall prestasjoner under en kjøring (Python, opptil 2.1.7) | Rettet i 2.1.8. Det gale tallet ble bare vist, ingenting ekstra ble låst opp. |
| Hurtigbufferen «App details» har bare noen titalls oppføringer | Normalt: den fylles bare ved behov når gratispakker løses inn, for apper Steam-katalogen ikke kan svare for. |
| Telefonen får ikke forbindelse | Samme Wi-Fi? Tillatt i brannmuren? Er fjernkontrollen slått på? Riktig adresse (ikke 127.0.0.1)? På farten: *På farten: gjennom Cloudflare (uten VPN)* / Tailscale. |
| Nettleseren advarer om sertifikatet | Som forventet (selvlaget sertifikat). Fortsett én gang. |
| Defender / SmartScreen / antivirus advarer («Trojan», «Wacatac») | En falsk alarm: programmet er ikke kodesignert og er pakket med PyInstaller. Last bare ned fra den offisielle utgivelsessiden og sammenlign med SHA-256 som vises der. Velg så *Tillat* i Windows Sikkerhet og meld det på [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: «appen er skadet» | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Logger

Fanen 📜 Logg → *Åpne loggfilen*. Sett nivået til *Alt* (`debug_log_level: all`) for å se hvert trinn. Hemmeligheter skjules automatisk, så du kan sende med utdrag fra loggen, se [Hjelp og kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/nb/SUPPORT.md).
