# Prvi koraci

## Prvo pokretanje u 4 koraka

1. **Pokreni Steam** i prijavi se.
2. **Pokreni Steam Idle Automation.** Tvoj se račun prepoznaje automatski (`loginusers.vdf`), a biblioteka se učitava iz lokalnog međuspremnika Steama – API ključ nije potreban.
3. **Test:** klikni **Test (2 min)**. Na popisu prijatelja na Steamu sada bi trebalo pisati da igraš Spacewar (AppID 480, Valveova besplatna probna igra). Ako piše, sve radi.
4. **Pokretanje:** odaberi ⏱ **Vrijeme igranja** ili 🏆 **Postignuća** i klikni **▶ Pokreni**.

Prozor možeš zatvoriti kad god želiš. Igre koje rade uredno se zaustavljaju, a sljedeće pokretanje nastavlja gdje je stalo.

## Pomoćnik za postavljanje: korak po korak kroz najvažnije postavke (2.9.1)

- **Pri prvom pokretanju** postavlja jedno po jedno pitanje, u devet kratkih koraka: jezik, Steam račun, vrijeme igranja, izgled, telefon, AI, slike i što radi zatvaranje prozora. Dobri su prijedlozi već odabrani ili označeni s „preporučeno”.
- **Ništa nije obavezno:** „Preskoči” ga zatvara u svakom trenutku, a sve se kasnije može promijeniti u postavkama. Tko program već koristi, ostaje na miru. Uvijek ga opet možeš pronaći u postavkama pod „Općenito”.

## Kartice

| Kartica | Što je ondje |
|---|---|
| 📊 Pregled | popisi za Vrijeme igranja i Postignuća, napredak, preostalo vrijeme, pokretanje/zaustavljanje |
| 🎁 Besplatni paketi | traženje i preuzimanje besplatnih paketa, popis želja, ključevi |
| ⚙ Postavke | sve što se može podesiti, uz alate (spremljene igre, prostor na disku, zbirke …) |
| 📜 Zapisnik | što program upravo radi, datoteka zapisnika, granice zapisnika |

## S API ključem ili bez njega?

| | bez ključa (lokalno) | s ključem *(preporučeno)* |
|---|---|---|
| Postavljanje | nema | besplatan ključ, 1 minuta |
| Privatan profil | radi | *Pojedinosti o igrama* moraju biti javne |
| Vremena igranja | ona sinkronizirana na ovom računalu | točna vremena igranja iz oblaka sa svih računala |
| Brojevi postignuća | samo igre koje Steam ima u međuspremniku | svaka igra, odmah |
| Idlanje / otključavanje | jednako | jednako |

**Kako do ključa:** otvori <https://steamcommunity.com/dev/apikey>, prijavi se, kao domenu upiši `localhost`, stavi kvačicu i klikni **Register**. Ključ od 32 znaka kopiraj u *Postavke → Steam Web API ključ* i klikni **Spremi**. Tvoj SteamID64 od 17 znamenki upisuje se sam.

> 🔐 Čuvaj ključ kao lozinku: nikad ga ne objavljuj u razgovoru ni na snimci zaslona.

## Dobre prve postavke

- **Ciljno vrijeme igranja:** koliko sati svaka igra treba dosegnuti (npr. 26). Igre koje su već iznad toga preskaču se.
- **Igara odjednom:** do 30 (Steam dopušta 32 po računu; program 2 ostavlja slobodna za tebe).
- **Popis izuzetaka:** ostavi na njemu igre sa zaštitom od varanja.

Pojedinosti za svako polje: [Pregled postavki](hr-Settings-Reference).

## Živi čvor na pregledu (4.0.0)

- **Jedan pogled kaže što radi:** svaka pokrenuta igra je točka svjetla koja putuje čeličnim žicama, narančasta za sate i plava za postignuća. Zelena je na putu dok se dodaju besplatni paketi. Dok nešto radi, i sam se čvor njiše u prostoru; kad ništa ne radi, miruje kao hladan čelik i ne troši računalnu snagu.
- **Novosti kao svjetlo:** svako novo postignuće pošalje jednom kroz cijeli čvor plavi prsten svjetla, a svaki novi besplatni paket zeleni.
- **Tvoj izbor:** u postavkama pod „Dizajn” čvor se može kretati, mirovati ili biti isključen. U malom prozoru seli se u pločicu „Sada radi”, pa popis ne gubi nijedan redak.

## Novi prozor radi glatko (2.0.7)

- **Dizajni i stranice:** novi dizajn više ne zamrzava prozor. Što vidiš, mijenja se odmah, ostalo slijedi. Stranice i izbornici otvaraju se bez spore animacije, a velike skupine postavki slažu se malo-pomalo.
- **Trčeće svjetlo:** spor komet sada klizi ravnomjerno umjesto da se trza.
- **Popisi:** sve igre koje rade su zelene. Klik na prazno mjesto uklanja oznaku, a oznaka ostaje na svojoj igri kad se popis skrati ili produlji. Enter otvara označenu igru, izbornik igre kaže kad nedostaje licencija, a kopiranje AppID-a potvrđuje se porukom.
