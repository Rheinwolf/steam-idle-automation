# Vanliga frågor och felsökning

## Frågor

**Kan jag bli avstängd?**
Ja, det kan hända. Avsnitt 4 i [Steams abonnentavtal](https://store.steampowered.com/subscriber_agreement/) förbjuder automatiserade program och nämner fejkad speltid som exempel. Valve kan därför begränsa eller stänga ett konto, även utan förvarning. Enskilda spel kan dessutom ha egna regler. Använd alltså programmet bara med **ditt eget** konto och **aldrig med spel som har fuskskydd**: där kan det leda till avstängning. Upplåsning av prestationer är avstängd från början.

**Måste spelet vara installerat?**
Nej. Bara *ett* installerat spel är till nytta, eftersom dess `steam_api64.dll` lånas – och inte ens det behövs längre sedan 0.7.3 (Steams egen `steamclient64.dll`).

**Kan jag spela som vanligt under tiden?**
Ja. Sedan 0.7.2 pausar idlandet medan du själv spelar. Steam kan visa det idlade spelet som ”spelar” för vänner. Sedan 1.5.2 också medan du spelar på en annan enhet, t.ex. en Steam Deck.

**Kan jag använda flera Steam-konton?**
Ja, sedan 1.5.9: *Inställningar → Steam-konton* växlar mellan konton som Steam redan kommer ihåg, utan lösenord. Bara ett konto är inloggat åt gången, så bara ett idlar åt gången.

**Varför 30 spel och inte fler?**
Steam tillåter 32 samtidigt per konto. 30 lämnar plats för dig.

**Måste datorn vara på?**
Ja, speltid räknas bara medan programmet körs. Stoppa och fortsätt när du vill – framstegen sparas.

**Flutter-programmet för datorn har avslutats**
Dess sista version är v2.2.8 och finns kvar på [en egen sida](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). En installerad kopia fortsätter fungera men får inga fler uppdateringar. Inställningar och framsteg är gemensamma: installera programmet från den här releasen och fortsätt. Telefonapparna finns kvar och kommer med varje release.

**Vart tog programmet vägen när jag stängde det?**
Med *Fönstrets X-knapp: Fortsätt köra bredvid klockan* fortsätter det idla och sitter som en liten ikon i meddelandefältet längst ned till höger i aktivitetsfältet (kanske bakom pilen ^). Klicka på den för översikten, använd menyn för att öppna fönstret igen eller *Avsluta*. Ändra det under *Inställningar → Extramaterial*.

**Jag hittade ett fel / ett säkerhetsproblem.**
Fel: skriv till oss, se [Hjälp och kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/sv/SUPPORT.md). Säkerhetsproblem: rapportera dem privat, se [säkerhetspolicyn](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/sv/SECURITY.md).

**Kan jag fråga Claude, ChatGPT eller en annan AI om framstegen?**
Ja: *Inställningar → AI-assistenter (MCP)*, se [AI-assistenter](sv-AI-Assistants).

**Vilka språk talar programmet?**
Python-programmet talar 17: engelska, tyska, franska, spanska, italienska, portugisiska (Brasilien), nederländska, polska, ryska, ukrainska, turkiska, japanska, kinesiska (förenklad och traditionell), koreanska, arabiska och hindi (1.4.0). Med *Inställningar → Språk: Auto / System* följer det visningsspråket i Windows och använder engelska om det språket saknas. En ändring gäller efter en omstart. **Ändra dig när du vill:** under ”Inställningar → Språk → Hantera språk” hämtar du fler språk med ett klick eller tar bort dem du inte behöver, utan en ny Setup och utan administratör. Ett språk som är valt men saknas hämtas av sig självt; det går att stänga av. (3.6.0) **35 språk i stället för 17:** programmet talar nu också Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Det gör även apparna för Android och iPhone och webbläsartillägget, och varje språk har en egen README. (3.6.3) **Lägg dit det så finns det:** lägg en språkfil i `languages` eller ett typsnitt i `fonts`, så kan du välja det efter nästa start. Radera det så är det borta. Inget annat behöver ändras. (3.6.5)

## Problem

| Problem | Lösning |
|---|---|
| Två liveaktiviteter på iPhone, och en har frusit | Öppna appen en gång, så försvinner den gamla. (3.9.9) |
| Köp kort som saknas: priset okänt | Datorn läser nu steg för steg priserna för alla set som passar, oavsett om telefonen är öppen. Den frågar tillräckligt långsamt för Steam, så en lång lista tar några timmar. Efter en omstart fortsätter den där den slutade. (3.9.8) |
| Fönstret går inte att flytta efter att en skärm har slagits på | Det kommer tillbaka av sig självt efter ungefär tre sekunder. Om inte: Esc, sedan Windows + vänsterpil. (3.9.4) |
| Fönstret täcker hela skärmen | **Lämna helskärm** – Tillbaka till fönstret: den här knappen, F11, Esc, ett dubbelklick på titelraden, eller dra i titelraden. (3.7.7) |
| Testet visar inget i Steam | Är Steam igång och inloggat? Samma Windows-användare? Titta på fliken 📜 Logg. |
| ”Steam init failed” (slutkod 3) | Steam körs inte, eller så vägrar det här spelet (några spel gör det). Det hoppas över. |
| ”DLL problem” (slutkod 2) | Steams `steamclient64.dll` hittades inte → kontrollera Steam-mappen i Inställningar, eller ställ `steam_library` på `game` och installera valfritt litet Steam-spel. |
| Bara ~600 spel i stället för alla | Uppdatera till 0.5.4+ (Steams nya appinfo-filer). Lägg till en API-nyckel för full noggrannhet. |
| Speltiderna ser för höga ut | Bara visningen – rättat i 0.7.9. Steams egen siffra är rätt. |
| Free Packages: ”rate limited” | Steams gräns (≈30 per 90 min). Programmet väntar av sig självt. |
| Free Packages: HTTP 403 | Paketet är spärrat för ditt konto eller din region; det hoppas över. Om *alla* misslyckas: logga in igen. |
| Inloggningsfönstret stängs direkt | Edge/Chrome uppdaterades; försök igen, eller en annan webbläsare. |
| Fönstret fryser vid *Leta efter uppdateringar* (Python, 1.2.5–1.4.3) | Rättat i 1.4.4. Installera 1.4.4 en gång med Windows-Setup från releasesidan (inte via uppdateringsfönstret). |
| Kontrollen av Steam-profilen börjar om vid mitt bibliotek gång på gång | Rättat i 1.4.6: svaren förblir färska i minst 7 dagar. *Utseenden och inställningar → Cache och Steam-katalog* ③ visar båda etapperna. |
| För högt prestationsantal under en körning (Python, upp till 2.1.7) | Rättat i 2.1.8. Den felaktiga siffran visades bara, inget extra låstes upp. |
| Cachen ”Appuppgifter” har bara några dussin poster | Normalt: den fylls bara vid behov när gratispaket löses in, för appar som Steam-katalogen inte kan svara om. |
| Telefonen kan inte ansluta | Samma wifi? Tillåten i brandväggen? Fjärrkontrollen påslagen? Rätt adress (inte 127.0.0.1)? På språng: *På språng: över Cloudflare (utan VPN)* / Tailscale. |
| Webbläsaren varnar för certifikatet | Väntat (egengjort certifikat). Fortsätt en gång. |
| Defender / SmartScreen / antivirus varnar (”Trojan”, ”Wacatac”) | Ett falskt larm: programmet är inte kodsignerat och packat med PyInstaller. Hämta bara från den officiella Releases-sidan och jämför SHA-256-summan som visas där. *Tillåt* det sedan i Windows-säkerhet och rapportera det på [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: ”appen är skadad” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Loggar

Fliken 📜 Logg → *Öppna loggfilen*. Ställ nivån på *Allt* (`debug_log_level: all`) för att se varje steg. Hemligheter döljs automatiskt, så du kan skicka med utdrag ur loggen, se [Hjälp och kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/sv/SUPPORT.md).
