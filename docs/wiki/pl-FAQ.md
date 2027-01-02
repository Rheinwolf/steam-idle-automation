# FAQ i rozwiązywanie problemów

## Pytania

**Czy mogę dostać bana?**
Tak, to możliwe. Punkt 4 [Umowy użytkownika Steam](https://store.steampowered.com/subscriber_agreement/) zabrania zautomatyzowanych programów i jako przykład podaje udawany czas gry. Valve może więc ograniczyć lub zamknąć konto, także bez ostrzeżenia. Poszczególne gry też mogą mieć własne zasady. Używaj więc programu tylko na **własnym** koncie i **nigdy z grami, które mają zabezpieczenie przed oszustwami**: tam może się to skończyć banem. Odblokowywanie osiągnięć jest domyślnie wyłączone.

**Czy gra musi być zainstalowana?**
Nie. Przydaje się tylko *jedna* zainstalowana gra, bo pożyczany jest jej `steam_api64.dll` – a od 0.7.3 nawet to nie jest potrzebne (`steamclient64.dll` od Steam).

**Czy mogę w tym czasie normalnie grać?**
Tak. Od 0.7.2 idle wstrzymuje się, gdy sam grasz. Znajomi mogą widzieć idlowaną grę jako „w grze”. Od 1.5.2 także wtedy, gdy grasz na innym urządzeniu, np. na Steam Decku.

**Czy mogę używać kilku kont Steam?**
Tak, od 1.5.9: *Ustawienia → Konta Steam* przełącza bez hasła między kontami, które Steam już pamięta. Zalogowane jest zawsze tylko jedno konto, więc idle działa też tylko na jednym.

**Dlaczego 30 gier, a nie więcej?**
Steam pozwala na 32 jednocześnie na konto. 30 zostawia ci zapas.

**Czy komputer musi być włączony?**
Tak, czas liczy się tylko, gdy program działa. Zatrzymuj i wznawiaj, kiedy chcesz – postęp jest zapisywany.

**Program Flutter na PC został zakończony**
Jego ostatnia wersja to v2.2.8 i pozostaje dostępna na [osobnej stronie](https://github.com/Rheinwolf/steam-idle-automation/releases/tag/v2.2.8). Zainstalowana kopia działa dalej, ale nie dostaje już aktualizacji. Ustawienia i postępy są wspólne: zainstaluj program z tego wydania i kontynuuj. Aplikacje na telefon zostają i są w każdym wydaniu.

**Gdzie zniknął program, gdy go zamknąłem?**
Przy *Przycisk X okna: działaj dalej przy zegarze* dalej idluje i siedzi jako mała ikona w obszarze powiadomień w prawym dolnym rogu paska zadań (może za strzałką ^). Kliknij ją, aby zobaczyć przegląd; menu ponownie otwiera okno lub *Zakończ*. Zmiana w *Ustawienia → Dodatki*.

**Znalazłem błąd / problem z bezpieczeństwem.**
Błędy: napisz do nas, zobacz [Pomoc i kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/pl/SUPPORT.md). Problemy z bezpieczeństwem zgłaszaj prywatnie, zobacz [politykę bezpieczeństwa](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/pl/SECURITY.md).

**Czy mogę zapytać Claude, ChatGPT lub inną AI o stan?**
Tak: *Ustawienia → Asystenci AI (MCP)*, zobacz [Asystenci AI](pl-AI-Assistants).

**Jakie języki zna program?**
Program w Pythonie zna 17: angielski, niemiecki, francuski, hiszpański, włoski, portugalski (Brazylia), niderlandzki, polski, rosyjski, ukraiński, turecki, japoński, chiński (uproszczony i tradycyjny), koreański, arabski i hindi (1.4.0). Z *Ustawienia → Język: Auto / System* podąża za językiem wyświetlania Windows i używa angielskiego, gdy tego języka brak. Zmiana działa po ponownym uruchomieniu. **Zmień zdanie, kiedy chcesz:** w „Ustawienia → Języki → Zarządzaj językami” jednym kliknięciem pobierzesz kolejne języki albo usuniesz zbędne, bez nowego Setupu i bez administratora. Wybrany język, którego brakuje, pobiera się sam; można to wyłączyć. (3.6.0) **35 języki zamiast 17:** program mówi teraz także w tych językach: Bahasa Indonesia, Tiếng Việt, ไทย, বাংলা, اردو. Tak samo aplikacje na Androida i iPhone'a oraz rozszerzenie przeglądarki, a każdy język ma własne README. (3.6.3) **Wrzucasz i jest:** włóż plik językowy do `languages` albo czcionkę do `fonts`, a po następnym uruchomieniu możesz je wybrać. Usuniesz plik i znika. Niczego więcej nie trzeba zmieniać. (3.6.5)

## Problemy

| Problem | Rozwiązanie |
|---|---|
| Dwie aktywności na żywo na iPhonie, jedna zamrożona | Otwórz aplikację raz, a stara zniknie. (3.9.9) |
| Kup brakujące karty: cena nieznana | Komputer odczytuje teraz po kolei ceny wszystkich pasujących zestawów, niezależnie od tego, czy telefon jest otwarty. Pyta Steam wystarczająco wolno, więc długa lista trwa kilka godzin. Po ponownym uruchomieniu kontynuuje tam, gdzie przerwał. (3.9.8) |
| Okna nie da się przesunąć po włączeniu monitora | Samo wraca po około trzech sekundach. Jeśli nie: Esc, a potem Windows + strzałka w lewo. (3.9.4) |
| Okno zakrywa cały ekran | **Wyjdź z pełnego ekranu** – Powrót do okna: ten przycisk, F11, Esc, dwukrotne kliknięcie paska tytułu albo przeciągnięcie paska tytułu. (3.7.7) |
| Test nic nie pokazuje w Steam | Czy Steam działa i jesteś zalogowany? Ten sam użytkownik Windows? Zajrzyj do zakładki 📜 Dziennik. |
| „Steam init failed” (kod 3) | Steam nie działa albo ta gra odmawia (niektóre gry). Zostaje pominięta. |
| „Problem z DLL” (kod 2) | Nie znaleziono `steamclient64.dll` Steam → sprawdź folder Steam w ustawieniach albo ustaw `steam_library` na `game` i zainstaluj jakąś małą grę Steam. |
| Tylko ~600 gier zamiast wszystkich | Zaktualizuj do 0.5.4+ (nowe fragmenty appinfo Steam). Dodaj klucz API dla pełnej dokładności. |
| Za wysokie czasy gry | Tylko wyświetlanie – naprawione w 0.7.9. Liczba Steam jest poprawna. |
| Free Packages: „rate limited” | Limit Steam (≈30 na 90 min). Program czeka sam. |
| Free Packages: HTTP 403 | Pakiet zablokowany dla twojego konta/regionu; zostaje pominięty. Jeśli zawodzą *wszystkie*: zaloguj się ponownie. |
| Okno logowania od razu się zamyka | Aktualizacja Edge/Chrome; spróbuj ponownie lub użyj innej przeglądarki. |
| Okno zawiesza się przy *Sprawdź aktualizacje* (Python, 1.2.5–1.4.3) | Naprawione w 1.4.4. Zainstaluj 1.4.4 raz za pomocą instalatora Windows ze strony wydań (nie przez okno aktualizacji). |
| Sprawdzanie profilu Steam wciąż zaczyna od mojej biblioteki | Naprawione w 1.4.6: odpowiedzi są aktualne co najmniej 7 dni. *Motywy i ustawienia → Pamięć podręczna i katalog Steam* ③ pokazuje oba etapy. |
| Za wysoka liczba osiągnięć podczas przebiegu (Python, do 2.1.7) | Naprawiono w 2.1.8. Błędna była tylko wyświetlana liczba, nic dodatkowego nie odblokowano. |
| Pamięć „Szczegóły aplikacji” ma tylko kilkadziesiąt wpisów | Normalne: zapełnia się tylko w razie potrzeby przy odbieraniu darmowych pakietów, dla aplikacji, na które katalog Steam nie zna odpowiedzi. |
| Telefon się nie łączy | Ta sama sieć Wi-Fi? Zapora zezwala? Pilot włączony? Właściwy adres (nie 127.0.0.1)? W drodze: *Poza domem: przez Cloudflare (bez VPN)* / Tailscale. |
| Przeglądarka ostrzega o certyfikacie | Normalne (certyfikat własny). Kontynuuj raz. |
| Defender / SmartScreen / antywirus ostrzega („Trojan”, „Wacatac”) | Fałszywy alarm: program nie ma podpisu cyfrowego i jest spakowany PyInstallerem. Pobieraj tylko z oficjalnej strony Releases i porównaj podany tam SHA-256. Potem *Zezwól* w Zabezpieczeniach Windows i zgłoś plik na [microsoft.com/wdsi/filesubmission](https://www.microsoft.com/en-us/wdsi/filesubmission) (*Incorrectly detected*). |
| macOS: „aplikacja jest uszkodzona” | `xattr -cr /Applications/SteamIdleAutomation.app` |

## Dzienniki

Zakładka 📜 Dziennik → *Otwórz plik dziennika*. Ustaw poziom na *Wszystko* (`debug_log_level: all`), aby zobaczyć każdy krok. Sekrety są ukrywane automatycznie, więc możesz przesłać fragmenty, zobacz [Pomoc i kontakt](https://github.com/Rheinwolf/steam-idle-automation/blob/main/docs/i18n/pl/SUPPORT.md).
