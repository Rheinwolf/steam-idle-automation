# Osiągnięcia 🏆

> Osiągnięcia są **domyślnie wyłączone**. Odblokowanie ich to twoja decyzja – wielu graczy uważa to za oszukiwanie we własnym profilu, a niektóre gry na to reagują.

## Tryby

- **Tylko osiągnięcia:** program przechodzi przez gry z osiągnięciami i je odblokowuje, bez nabijania czasu (5-sekundowa sesja na grę).
- **Widok osiągnięć gry** (0.6.7): prawy klik na grze › *Osiągnięcia …* pokazuje każde osiągnięcie z jego procentem odblokowań. Odblokuj lub **zablokuj ponownie** pojedyncze osiągnięcia.
- **Naturalne odblokowywanie** (0.6.8): najpierw najczęstsze osiągnięcia (wg światowego procentu), z losową przerwą – wygląda jak prawdziwa gra, a nie 50 trofeów w sekundę.

## Ustawienia

| Ustawienie | Znaczenie |
|---|---|
| Jednocześnie (`achievements_max_parallel`) | osobno od czasu gry, domyślnie 1 |
| Maksymalnie na grę (`achievements_max`) | `0` = wszystkie |
| Przerwa między (`achievements_delay_seconds`) | sekundy między dwoma osiągnięciami |
| Losowo do (`achievements_delay_max_seconds`) | przy naturalnym odblokowywaniu: losowa przerwa między obiema wartościami |
| Naturalna kolejność (`achievements_natural`) | częste najpierw |
| Kolejność (`achievements_order`) | postęp, najwięcej/najmniej osiągnięć, najwięcej otwartych, nazwa, losowo |

## Tempo odblokowywania jak przy prawdziwej grze (1.5.4)

Dla trybu Osiągnięcia: kolejność i przerwy odpowiadają prawdziwemu przejściu gry zamiast stałej liczby sekund. Każda gra pozostaje cały czas otwarta i zajmuje swoje miejsce. Przeznaczone dla osiągnięć jednoosobowych na własnym koncie; lista wykluczeń (gry wieloosobowe i z anti-cheatem) nadal obowiązuje.

- **Kolejność i przerwy według światowych wskaźników odblokowań:** najpierw częste osiągnięcia, a im rzadsze następne, tym dłuższa przerwa. Ustawiasz godziny na grę albo średnią liczbę minut na osiągnięcie.
- **Albo jak w publicznym profilu znajomego:** ta sama kolejność i te same przerwy co w jego czasach odblokowań, w razie chęci szybciej. Osiągnięcia, których znajomy nie ma, i gry, których profil nie pokazuje, idą według wskaźników światowych albo pozostają zablokowane – wybór należy do ciebie.
- **Domyślnie wyłączone, każda wartość do ustawienia:** nowa grupa *Tempo odblokowywania (jak przy graniu)* w ustawieniach z losowym odchyleniem, najkrótszą i najdłuższą przerwą oraz podglądem na żywo (`ach_pace_*` w `config.json`). Lista wykluczeń nadal obowiązuje, zatrzymany przebieg rusza później dalej, a Steam jak zawsze pokazuje prawdziwą datę odblokowania.

## Tempo odblokowywania według prawdziwych profili (2.5.4)

- **Kilka profili:** Do pięciu publicznych profili może służyć jako szablon. Aplikacja bierze pierwszy pasujący albo ten z największą liczbą osiągnięć. Pomija profile prywatne, ze zbyt małą liczbą godzin odblokowania oraz takie, w których większość osiągnięć przyszła w tej samej chwili.
- **Pasuje do twojego czasu:** Przejmij kolejność i przerwy albo tylko kolejność, a cały szablon rozciągnij lub skróć do wybranych godzin. Osiągnięcia, których profil nie ma, mogą wejść pomiędzy, gdzie pasuje ich wskaźnik światowy. Na życzenie w nocy nic się nie odblokowuje.
- **Podgląd dla gry:** „Szablon tempa” w osiągnięciach gry pokazuje kolejność, przerwę i przewidywany czas, zanim cokolwiek się stanie. Każda gra może mieć własny profil.
- **Zapisuje się niewiele:** Tylko nazwy osiągnięć i sekundy między nimi, bez nazwy, bez SteamID, bez daty. Wstrzymana gra idzie dalej z tym samym szablonem, także offline (30 dni, do ustawienia, do usunięcia na stronie pamięci podręcznej).

## Utracone 100 %: ukończone gry, które dostały nowe osiągnięcia (3.2.0)

Twórca dodaje osiągnięcia do gry, którą dawno ukończyłeś, i gra po cichu spada poniżej 100 %. Program pamięta twoje perfekcyjne gry, porównuje je ze Steam i daje znać. Z kluczem Web API pytany jest sam Steam; bez klucza czytane są tylko pliki klienta Steam na tym PC, więc niektóre zmiany widać późno.

- **Program pilnuje twoich perfekcyjnych gier:** gdy twórca doda osiągnięcia do dawno ukończonej gry albo część zostanie wyzerowana, gra po cichu spada poniżej 100 %. Teraz dostajesz wiadomość, a lista pokazuje, która to gra, kiedy to się stało i ilu osiągnięć brakuje.
- **Z powrotem do 100 %:** wybierasz, czy tryb osiągnięć bierze takie gry od razu, czeka kilka dni, czy zostawia je tobie. Przycisk na liście przekazuje jedną grę albo wszystkie, po pytaniu.
- **Naprawione:** tryb osiągnięć nigdy więcej nie zaglądał do gry raz ukończonej, więc późniejsze osiągnięcia zostawały zablokowane na zawsze.
- **Wszystko do ustawienia:** jak często sprawdza, co zgłasza i od ilu nowych osiągnięć, gry z rodziny Steam, wiadomości na PC i telefonie.
- **Android i iPhone:** ta sama lista z tymi samymi przyciskami, na stronie osiągnięć i na pierwszej stronie, gdy tylko jakaś gra jest otwarta.

## Najszybsze 100 %, szukanie poradników i osiągnięcia w czasie (1.6.5)

- **Która gra jest prawie ukończona?** *Najszybsze 100 % …* w przeglądzie i w statystykach układa nieukończone gry według tego, ile jeszcze zostało, na podstawie światowych wskaźników odblokowań brakujących ci osiągnięć. Wysiłek to liczba punktów do porównywania gier, a nie liczba godzin.
- **Poradnik do każdego osiągnięcia:** *Szukaj poradnika* otwiera wyszukiwanie dokładnie tego osiągnięcia na Steam, w Google, DuckDuckGo, Bing, YouTube lub pod własnym adresem.
- **Osiągnięcia w czasie:** wykres słupkowy w statystykach pokazuje twoje odblokowania na dzień, tydzień, miesiąc lub rok, z najlepszym dniem i dniami z rzędu. Z kluczem API daty pochodzą ze Steam, bez klucza z plików klienta Steam na tym komputerze. Wszystkie opcje są w ustawieniach (`ach_fast_*`, `ach_guide_*`, `ach_chart_*`).

## Listy

Zakładki **Wszystkie / Otwarte / Ukończone / Sprawdzone / Pominięte**. *Sprawdzone* to gry, w których nic nie dało się odblokować (np. osiągnięcia chronione przez serwer).

- **Ponów chronione:** karty Osiągnięć mają nowy przycisk *🔁 Ponów chronione (n)*, jak *Ponów pominięte* w Free Packages. Odsyła każdy tytuł z *Sprawdzone* z powrotem do *Otwarte*, a następny przebieg Osiągnięć sprawdza go ponownie z aktualną listą Steam. Osiągnięć, które Steam oznacza jako chronione (tylko serwer), nadal nie odblokuje żadne narzędzie – ponowienie pomaga, gdy gra została zaktualizowana lub wcześniej coś poszło nie tak. (0.9.4) Od 0.9.6 przycisk *🔁 Ponów ▾* pojawia się tylko na karcie *Sprawdzone*, z odstępem i bez liczby; jego menu oferuje wszystkie chronione tytuły, a pojedynczy tytuł ponawia się prawym klikiem.
- **Brak licencji:** Po darmowym weekendzie, zwrocie lub wypożyczeniu gra zostaje na liście, ale Steam już jej nie uruchamia. Takie gry liczą się jako sprawdzone, zamiast zawodzić w każdym przebiegu, i wracają same, gdy tylko będą Twoje. (1.7.5)
- **Sesja idzie dalej:** Steam nie odblokowuje osiągnięć z DLC, którego nie ma na koncie, a program i tak pukał do każdych drzwi. Teraz najpierw pyta Steam, pomija je, odhacza grę, gdy cała reszta jest gotowa, i oddaje miejsce następnej. Pomijane są też osiągnięcia zarchiwizowane przez twórcę. (2.4.5)
- **„Brakujące DLC”:** przycisk nad listą osiągnięć pokazuje każde takie DLC z grą, liczbą osiągnięć i ceną. Darmowe otwiera się w Steam jednym kliknięciem; program sam nigdy niczego nie kupuje ani nie dodaje. (2.4.5)
- **Wraca sama:** gdy DLC jest już na koncie, 10 minut po otwarciu go w Steam albo po 7 dniach gra znów jest otwarta. Wszystko można ustawić lub wyłączyć. (2.4.5)
- **Bez przerwy po odmowie:** gdy Steam odrzuci osiągnięcie, program nie czeka już przed następnym. (2.4.5)
- **Numery wierszy:** numer po lewej stronie pokazuje miejsce na aktualnie wyświetlanej liście. Służy tylko orientacji podczas przewijania i niczego nie sortuje; kolejność ustala menu. Można wyłączyć w ustawieniach. (1.7.6)

## Chronione osiągnięcia

Niektóre gry trzymają osiągnięcia na swoich serwerach. Program czyta schemat Steam (`appcache/stats/UserGameStatsSchema_<id>.bin`) i pomija je, zamiast próbować w kółko. Gry odrzucone przez Steam (np. błąd inicjalizacji) są pomijane w bieżącym przebiegu.

## Liczby z góry

Z kluczem API widzisz *odblokowane / wszystkie* dla każdej gry od razu, a gry ze 100 % są pomijane automatycznie. Bez klucza liczby pokazują tylko gry, które Steam już ma w pamięci.

**Dwa liczniki osiągnięć** (1.0.9): *Cała biblioteka* liczy każde osiągnięcie każdej posiadanej gry. *Jak profil Steam* pomija gry oznaczone w sklepie „Steam is learning about this game” – Steam nie wlicza ich do gabloty osiągnięć ani ukończonych gier. Każdy licznik włączasz lub wyłączasz w Ustawieniach obok *Naturalnego odblokowywania*. Pierwsze sprawdzenie czyta jedną stronę sklepu co 2 sekundy, potem wynik jest zapamiętany (`profile_features_cache.json`). Gier bez strony w sklepie nie da się sprawdzić – są liczone. Od wersji 1.1.3 ustawienia pokazują postęp tego sprawdzania (*sprawdzono x z y gier*), a *Sprawdź od nowa …* całkowicie usuwa pamięć podręczną i sprawdza wszystkie gry ponownie.

**Cały katalog Steam** (1.1.9): z *Zapisuj w cache cały katalog Steam* aplikacja sprawdza nie tylko twoją bibliotekę, ale każdą aplikację na Steam – najpierw twoje gry, potem resztę. Nowe gry są wtedy znane już w chwili pojawienia się. *Aktualizuj katalog* pyta tylko o nowe i zmienione aplikacje (także sam raz dziennie), *Odbuduj katalog …* usuwa `steam_catalog.json` i `profile_features_cache.json` i zaczyna od zera. Pierwszy pełny przebieg trwa około dwóch dni w tle. Wymaga klucza Web API i SteamID64.

**Wszystko w katalogu** (1.2.0): katalog zapamiętuje też dane sklepu każdej aplikacji – rodzaj (gra, demo, DLC, mod, oprogramowanie, ścieżka dźwiękowa …), cenę, rabat i czy ma osiągnięcia lub karty kolekcjonerskie. Liczby osiągnięć i sprawdzanie profilu dotyczą tylko aplikacji z osiągnięciami. *Statystyki katalogu …* pokazują sumy.

**Sprawdzanie profilu Steam znów obejmuje cały katalog (najpierw liczby, 429 zwalnia)** (1.2.8): gry oznaczone w sklepie jako *Osiągnięcia Steam* są sprawdzane, nawet gdy ich dokładna liczba jest jeszcze nieznana, a sprawdzanie obejmuje cały katalog, gdy tylko liczby dotrą, bez czekania na szczegóły sklepu.

**Potencjał osiągnięć** (1.2.0): karta Osiągnięcia pokazuje też, ile osiągnięć miałbyś po aktywowaniu wszystkich free packages i odblokowaniu każdego osiągnięcia w nich (*Potencjał …*: twoje osiągnięcia, free packages, których jeszcze nie masz, ich osiągnięcia, suma, co zostało i free packages z największą liczbą osiągnięć). Aplikacje, które już masz, liczą się raz.

**Tabela: co jest możliwe na całym Steam** (2.2.1): **Wszystko na pierwszy rzut oka:** mała tabela na karcie Osiągnięcia ma trzy wiersze: *Biblioteka*, *Ze wszystkimi darmowymi pakietami* i *Wszystkie gry na Steam*. Każdy pokazuje gry, ich osiągnięcia, to, co już masz, a pod *Liczy się dla Steam* część widoczną w twoim profilu. Każdy wiersz zawiera ten nad nim. **Żadnych wymyślonych liczb:** ostatni wiersz potrzebuje katalogu Steam w pamięci podręcznej; do tego czasu mówi o tym zamiast pokazywać zero. Dopóki są niesprawdzone gry, *≥* oznacza „co najmniej”. Gry, których nie można już kupić, są pominięte, a uwaga podaje, ile to osiągnięć. **Do dostosowania:** przycisk *Tabela* ją zwija; kolumny, gry wycofane ze sprzedaży i dema przełączysz w ustawieniach. W niskim oknie pierwszeństwo ma lista, kliknięcie przycisku i tak pokaże tabelę.

## Edytor statystyk i osiągnięć (1.3.7)

Prawy klik na grze → *Edytuj statystyki (zmień wartości) …* otwiera wszystkie statystyki gry: nazwę, bieżącą wartość, wartość domyślną i limity ustalone przez grę. Stuknij wiersz, wpisz nową wartość (`1 000`, `1,5` i `1.5` działają) i naciśnij *Zapisz*. Zanim cokolwiek trafi do Steam, program sprawdza zasady gry: poniżej minimum, powyżej maksimum lub mniej niż wcześniej przy statystyce, która może tylko rosnąć, jest blokowane; skok większy, niż gra pozwala na zapis, albo bardzo duża zmiana wyświetla ostrzeżenie. 🔒 oznacza chronione statystyki (zmienić je może tylko serwer gry), ⌀ średnie (tylko do odczytu).

Przed każdym zapisem stare wartości trafiają do `stats_backups/<AppID>/` w folderze danych; *Kopia zapasowa …* je przywraca. *Zresetuj wszystko …* (najpierw włącz w ustawieniach) resetuje każdą statystykę, na życzenie także każde osiągnięcie – Steam nie może tego cofnąć. Wszystkie opcje są w *Ustawienia → Edytor statystyk i osiągnięć*; zobacz [opis ustawień](pl-Settings-Reference).

## Zestawy osiągnięć z celami (2.5.9)

- **Karta „Zestawy”:** Kliknij grę prawym przyciskiem → osiągnięcia → „Zestawy”. Każda aktualizacja, DLC lub klasa, którą Steam podaje jako zestaw, ma własny wiersz z paskiem, tym, czego brakuje, i tym, co nieosiągalne.
- **Cel dla zestawu:** 50%, liczba albo 0, by go nie ruszać. „Odblokuj do celu” odblokowuje dokładnie tyle, domyślnie najpierw najczęstsze.
- **Tryb automatyczny się tego trzyma:** Gdy wszystkie zestawy są u celu, gra zostaje odhaczona, a miejsce dostaje następna. Nowy cel otwiera ją ponownie.
- **Ręcznie też:** Osiągnięcia z brakującego DLC i zarchiwizowane mają znak 🧩 i są pomijane przy ręcznym odblokowywaniu, tak jak dotąd w trybie automatycznym.
- **Uczciwy wynik:** Po zapisie program sprawdza jeszcze raz i podaje, ile Steam pominął, odrzucił lub cofnął.
