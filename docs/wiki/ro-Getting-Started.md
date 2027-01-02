# Primii pași

## Prima pornire în 4 pași

1. **Pornește Steam** și conectează-te.
2. **Pornește Steam Idle Automation.** Contul tău este găsit automat (`loginusers.vdf`), iar biblioteca se încarcă din cache-ul local al lui Steam – nu este nevoie de cheie API.
3. **Test:** dă clic pe **Test (2 min)**. În lista ta de prieteni Steam ar trebui să vezi acum „Joacă Spacewar” (AppID 480, jocul de test gratuit al Valve). Dacă da, totul funcționează.
4. **Pornește:** alege ⏱ **Timp de joc** sau 🏆 **Realizări** și dă clic pe **▶ Pornește**.

Poți închide fereastra oricând. Jocurile pornite se opresc curat, iar următoarea pornire continuă de unde ai rămas.

## Asistent de configurare: pas cu pas prin cele mai importante setări (2.9.1)

- **La prima pornire** pune câte o singură întrebare, în nouă pași scurți: limba, contul Steam, timpul de joc, stilul, telefonul, AI, imaginile și ce face închiderea ferestrei. Propunerile bune sunt deja alese sau marcate cu „recomandat”.
- **Nimic nu este obligatoriu:** „Sari peste” îl închide oricând, iar totul poate fi schimbat mai târziu în setări. Cine folosește deja programul nu este deranjat. Îl găsești din nou oricând în setări, la „General”.

## Filele

| Filă | Ce este acolo |
|---|---|
| 📊 Prezentare generală | listele pentru Timp de joc și Realizări, progres, timp rămas, pornire/oprire |
| 🎁 Free Packages | caută și revendică pachete gratuite, listă de dorințe, chei |
| ⚙ Setări | tot ce se poate regla, plus unelte (salvări, spațiu pe disc, colecții …) |
| 📜 Jurnal | ce face programul chiar acum, fișierul jurnal, limitele jurnalului |

## Cu sau fără cheie API?

| | fără cheie (local) | cu cheie *(recomandat)* |
|---|---|---|
| Setup | niciuna | cheie gratuită, 1 minut |
| Profil privat | funcționează | *Detalii despre joc* trebuie să fie public |
| Timpi de joc | cei sincronizați pe acest PC | timpi exacți din cloud, de pe toate PC-urile |
| Numere de realizări | doar jocurile pe care Steam le are în cache | fiecare joc, imediat |
| Idle / deblocare | identic | identic |

**Cum obții o cheie:** deschide <https://steamcommunity.com/dev/apikey>, conectează-te, scrie `localhost` ca domeniu, bifează căsuța, dă clic pe **Register**. Copiază cheia de 32 de caractere în *Setări → Cheie API* și dă clic pe **Salvează**. SteamID64-ul tău de 17 cifre se completează singur.

> 🔐 Poartă-te cu cheia ca și cu o parolă: nu o pune niciodată într-un chat sau într-o captură de ecran.

## Primele setări bune

- **Timp de joc țintă:** câte ore să atingă fiecare joc (de ex. 26). Jocurile care au deja mai mult sunt sărite.
- **Jocuri deodată:** până la 30 (Steam permite 32 pe cont; programul păstrează 2 libere pentru tine).
- **Lista de excluderi:** lasă în ea jocurile cu antitrișare.

Detalii pentru fiecare câmp: [Referința setărilor](ro-Settings-Reference).

## Nod viu în prezentarea generală (4.0.0)

- **O privire arată ce rulează:** fiecare joc care rulează este un punct de lumină ce călătorește pe firele de oțel, portocaliu pentru ore și albastru pentru realizări. Un punct verde este pe drum cât timp se adaugă pachete gratuite. Cât timp rulează ceva, nodul însuși se leagănă în spațiu; dacă nu rulează nimic, stă nemișcat ca oțelul rece și nu consumă putere de calcul.
- **Noutățile vin ca lumină:** fiecare realizare nouă trimite un inel de lumină albastru prin tot nodul, fiecare pachet gratuit nou unul verde.
- **Tu alegi:** în setări, la „Design”, nodul se poate mișca, poate sta pe loc sau poate fi oprit. Într-o fereastră mică se mută în caseta „Rulează acum”, așa că lista nu pierde niciun rând.

## Fereastra nouă merge fluid (2.0.7)

- **Designuri și pagini:** un design nou nu mai blochează fereastra. Ce vezi se schimbă imediat, restul urmează. Paginile și meniurile se deschid fără animație lentă, iar grupurile mari de setări se construiesc bucată cu bucată.
- **Lumină mișcătoare:** o cometă lentă alunecă acum uniform în loc să se miște sacadat.
- **Liste:** toate jocurile pornite sunt verzi. Un clic pe un loc gol șterge marcajul, iar marcajul rămâne pe jocul lui când lista se scurtează sau se lungește. Enter deschide jocul marcat, meniul jocului spune când lipsește o licență, iar copierea unui AppID este confirmată.
