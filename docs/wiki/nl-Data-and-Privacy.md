# Gegevens en privacy

## Waar staan mijn gegevens?

Standaard in **`Documenten/Steam Idle Automation`** – gedeeld door beide programma's en alle versies. *Instellingen → Gegevensmap* kan omschakelen naar: naast het programma (portable), de app-gegevensmap van het systeem of een map naar keuze. Bestaande bestanden worden gekopieerd, niets wordt verwijderd.

## Bestanden

| Bestand | Inhoud |
|---|---|
| `config.json` | alle instellingen |
| `done.json` / `achievements_done.json` | voltooide games (zodat je kunt stoppen en verdergaan) |
| `claimed_free.json` | geclaimde en overgeslagen gratis pakketten, activatieteller |
| `free_cache.json`, `appdetails_cache.json`, `license_kinds_cache.json`, `store_tags_cache.json`, `prices_cache.json` | caches van Steam-winkelgegevens; `free_cache.json` en `appdetails_cache.json` worden leesbaar opgeslagen, één item per regel (3.3.8) |
| `steam_catalog.json` (3.6.2) | alle caches, in een eigen map (standaard `<gegevensmap>\cache`, te wijzigen in de instellingen); nieuw in 3.6.2: `steam_catalog.json` = elke app op Steam met zijn aantal prestaties |
| `eta_stats.json` | wat de tijdschatting heeft geleerd |
| `window_python.json`, `window_flutter.json` | waar het venster de vorige keer stond (monitor, positie, grootte, gemaximaliseerd/volledig scherm) |
| `first_seen.json` | wanneer een game voor het eerst verscheen (terugbetalingsbescherming) |
| `own_prices.json` | je eigen prijzen (doel prijs per uur) |
| `free_watch.json`, `wishlist_alerts.json` | geheugen van wachter en koopjesalarm |
| `keys_redeemed.json` | geactiveerde keys, **gemaskeerd** |
| `remote_tls_cert.pem`, `remote_tls_key.pem`, `remote_tls.json` | certificaat van de telefoonbediening |
| `steam_idle.log` (+ delen) | logbestand |
| `savegames/`, `collections_backup/` | back-ups |
| `location.json` (per gebruiker) | welke gegevensmap actief is |

## Leesbare, gesorteerde bestanden (3.6.0)

Alle JSON-bestanden worden leesbaar opgeslagen, één item per regel, gesorteerd van A tot Z en van 0 tot oneindig (AppID's op waarde: 9, 10, 100). Een nieuw item, bijvoorbeeld een nieuw gecontroleerde game, komt op zijn plek in plaats van aan het eind. Lijsten waarvan de volgorde ertoe doet (collectieregels, zoekresultaten, tijdlijnen) houden hun volgorde. Het logbestand wordt niet gewijzigd.

## Veilig opslaan en herstellen (3.4.5)

- Elk bestand wordt eerst naar een tijdelijk bestand met een unieke naam geschreven, gecontroleerd en pas dan omgewisseld. Een crash, stroomuitval of volle schijf laat de vorige versie ongemoeid.
- Vóór elke keer opslaan blijft de laatste goede versie bewaard als `<bestand>.bak` (één kopie per bestand). Is een bestand bij het starten beschadigd, dan herstelt het programma het automatisch uit `.bak`, bewaart het beschadigde als `<bestand>.corrupt` en laat je dat weten.
- Beide programma's mogen tegelijk draaien: bij opslaan worden alleen de instellingen geschreven die je echt hebt gewijzigd en blijven de wijzigingen van het andere programma behouden (bij dezelfde instelling wint de latere opslag). Lijsten met voltooide spellen worden samengevoegd, er gaat niets verloren.
- Mislukt het opslaan (schijf vol, geen schrijfrechten), dan zie je een duidelijke melding – het wordt nooit als opgeslagen getoond.

## Wat gaat waarheen

- Het programma praat **alleen** met Steam (winkel, community, Web API) en – als je het gebruikt – IsThereAnyDeal en GitHub (updatecontrole).
- Geen telemetrie, geen account bij ons, geen cloud.
- Telefoonbediening: telefoon ↔ pc rechtstreeks, versleuteld.

## Geheimen

- **Steam-wachtwoord:** nooit nodig, nooit opgeslagen.
- **Winkelcookies:** op Windows in Referentiebeheer; elders alleen in `config.json` als *Onthoud mij* aanstaat.
- **API-key:** in `config.json`. Het logboek verbergt keys, cookies en codes automatisch.
- Deel `config.json` of screenshots van de instellingen niet.

## Alles verwijderen

Verwijder het programma en daarna `Documenten/Steam Idle Automation`. Verwijder op Windows het item `SteamIdleAutomation/FreePackagesCookies` in Referentiebeheer.
