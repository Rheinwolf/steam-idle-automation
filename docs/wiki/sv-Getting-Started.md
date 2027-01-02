# Kom igång

## Första starten i 4 steg

1. **Starta Steam** och logga in.
2. **Starta Steam Idle Automation.** Ditt konto hittas automatiskt (`loginusers.vdf`) och biblioteket läses in från Steams lokala cache – ingen API-nyckel behövs.
3. **Test:** klicka på **Test (2 min)**. I din vänlista på Steam ska det nu stå ”Spelar Spacewar” (AppID 480, Valves kostnadsfria testspel). Gör det det fungerar allt.
4. **Starta:** välj ⏱ **Speltid** eller 🏆 **Prestationer** och klicka på **▶ Starta**.

Du kan stänga fönstret när som helst. Spel som körs avslutas snyggt, och nästa start fortsätter där du slutade.

## Installationsguide: steg för steg genom de viktigaste inställningarna (2.9.1)

- **Vid första starten** ställer den en fråga i taget, i nio korta steg: språk, Steam-konto, speltid, utseende, telefon, AI, bilder och vad som händer när fönstret stängs. Bra förslag är redan valda eller märkta ”rekommenderas”.
- **Inget är ett måste:** ”Hoppa över” stänger den när som helst, och allt går att ändra senare i inställningarna. Den som redan använder programmet störs inte. Du hittar den igen när som helst i inställningarna under ”Allmänt”.

## Flikarna

| Flik | Vad som finns där |
|---|---|
| 📊 Översikt | listorna för Speltid och Prestationer, framsteg, tid kvar, starta/stoppa |
| 🎁 Free Packages | sök och lös in gratispaket, önskelista, nycklar |
| ⚙ Inställningar | allt som går att ställa in, plus verktyg (sparfiler, diskutrymme, samlingar …) |
| 📜 Logg | vad programmet gör just nu, loggfil, loggens gränser |

## Med eller utan API-nyckel?

| | utan nyckel (lokalt) | med nyckel *(rekommenderas)* |
|---|---|---|
| Setup | ingen | kostnadsfri nyckel, 1 minut |
| Privat profil | fungerar | *Speldetaljer* måste vara offentliga |
| Speltider | de som är synkade på den här datorn | exakta speltider i molnet från alla datorer |
| Antal prestationer | bara spel som Steam har cachat | alla spel, direkt |
| Idla / låsa upp | samma | samma |

**Skaffa en nyckel:** öppna <https://steamcommunity.com/dev/apikey>, logga in, skriv `localhost` som domän, kryssa i rutan och klicka på **Registrera**. Kopiera nyckeln på 32 tecken till *Inställningar → API-nyckel* och klicka på **Spara**. Ditt 17-siffriga SteamID64 fylls i av sig självt.

> 🔐 Behandla nyckeln som ett lösenord: lägg aldrig ut den i en chatt eller på en skärmbild.

## Bra första inställningar

- **Målspeltid:** hur många timmar varje spel ska nå (till exempel 26). Spel som redan ligger över det hoppas över.
- **Spel samtidigt:** upp till 30 (Steam tillåter 32 per konto; programmet håller 2 lediga åt dig).
- **Undantagslista:** låt spelen med anti-cheat stå kvar där.

Detaljer om varje fält: [Inställningsreferens](sv-Settings-Reference).

## Levande knut på översikten (4.0.0)

- **En blick visar vad som körs:** varje spel som körs är en ljuspunkt som vandrar längs ståltrådarna, orange för timmar och blå för prestationer. En grön punkt är på väg medan gratispaket läggs till. Så länge något körs gungar själva knuten i rummet; körs inget står den still som kallt stål och kostar ingen datorkraft.
- **Nyheter som ljus:** varje ny prestation skickar en blå ljusring genom hela knuten, varje nytt gratispaket en grön.
- **Du väljer:** i inställningarna under ”Design” kan knuten röra sig, stå still eller vara avstängd. I ett litet fönster flyttar den in i rutan ”Körs nu”, så listan förlorar ingen rad.

## Det nya fönstret går mjukt (2.0.7)

- **Utseenden och sidor:** ett nytt utseende fryser inte längre fönstret. Det du ser ändras direkt, resten följer. Sidor och menyer öppnas utan långsam animering, och stora inställningsgrupper byggs upp bit för bit.
- **Löpande ljus:** en långsam komet glider nu jämnt i stället för att röra sig ryckigt.
- **Listor:** alla spel som körs är gröna. Ett klick på en tom yta tar bort markeringen, och markeringen stannar på sitt spel när listan blir kortare eller längre. Enter öppnar det markerade spelet, spelmenyn säger när en licens saknas, och kopiering av ett AppID bekräftas.
