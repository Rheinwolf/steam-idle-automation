# Free Packages 🎁

Steam regularnie rozdaje gry, DLC i narzędzia za darmo („darmowe licencje”). Program je znajduje i dodaje do twojego konta – jak kolekcjoner, który chodzi po sklepie i zbiera każdą darmową próbkę.

## Logowanie

Odbieranie wymaga logowania do sklepu Steam (ciasteczka `sessionid` + `steamLoginSecure`).

1. Zakładka 🎁 → **🌐 Logowanie Steam**. Otworzy się małe okno przeglądarki (Edge/Chrome/Brave).
2. Zaloguj się normalnie (ze Steam Guard). Okno zamknie się samo.
3. W Windows ciasteczka są zapisywane w **Menedżerze poświadczeń Windows** (wpis `SteamIdleAutomation/FreePackagesCookies`), nie jawnym tekstem. *Zapamiętaj mnie* odnawia je co 24 godziny w tle.

## Wyszukiwanie i filtry

- Rodzaje: gry, dema (domyślnie wyłączone), DLC, oprogramowanie, ścieżki dźwiękowe, mody.
- Tylko z osiągnięciami (włączone), tylko z kartami, fraza wyszukiwania.
- **Tylko rozdawnictwa** (`free_only_promos`): tylko czasowe oferty -100 %, bez free-to-play.
- **Tylko lista życzeń**, pomijaj ignorowane, pomijaj posiadane.
- Wklej listę SubID z **SteamDB**.

## Sprawdzenia przed odebraniem (3.0.5)

Program pyta Steam, co już posiadasz, co jest na liście życzeń i ignorowanych, i pomija pakiety, które Steam i tak by odrzucił (DLC bez gry podstawowej, brak strony w sklepie). Oszczędza czas i aktywacje.

**DLC, ścieżki dźwiękowe i mody (3.3.5):** gra podstawowa pochodzi z danych sklepu Steam lub, dla modów społeczności, ze strony sklepu. Steam odrzuca taki pakiet bez gry podstawowej pustym HTTP 500; program sprawdza wtedy sklep, trwale pomija pakiet (*needs the base game …*) i nie traktuje tego jako oznaki cooldownu.

## Limit Steam

Steam pozwala na około **30 aktywacji na 90 minut** (okno przesuwne). Program sam je liczy (`free_window_limit` / `free_window_minutes`, do ustawienia) i czeka w przerwie (domyślnie 91 minut), zamiast zasypywać Steam.

## Wyjaśnione błędy

Każda odpowiedź Steam (wszystkie 84 kody wyniku zakupu) jest pokazana prostymi słowami, w grupach (limit, już posiadane, blokada regionalna, …). **HTTP 403 przy ważnym logowaniu** = pakiet zablokowany, zostaje pominięty. Po 3 potwierdzonych odmowach pakiet jest pomijany automatycznie (`free_max_item_rejections`). Prawy klik › *Pomiń* / *Spróbuj ponownie* ręcznie.

**Brak internetu (3.3.1):** jeśli Steam jest całkowicie nieosiągalny, nie liczy się to jako odmowa. Program pokazuje *Brak internetu*, czeka na powrót połączenia i ponawia ten sam pakiet. Awaria nigdy więc nie wywołuje przerwy ani automatycznego pominięcia.

## Automatyczny potok

Po odebraniu opcjonalnie: przeładuj bibliotekę → odblokuj osiągnięcia → nabijaj czas → od nowa (`pipeline_*`). Wszystko w tle.

## Strażnik (3.1.2)

Co N godzin sprawdza nowe rozdawnictwa (`free_watch_hours`, 0 = wył.) i je odbiera (albo tylko zgłasza).

## Porządkowanie darmowych licencji (3.1.3)

Pokazuje darmowe licencje konta z rodzajem (gra, demo, DLC, oprogramowanie) i osiągnięciami. Usuń, czego nie chcesz (np. wszystkie dema). **Gry z osiągnięciami są domyślnie chronione.**
