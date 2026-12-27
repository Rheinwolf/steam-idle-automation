# Wiersz poleceń i tryb serwera ⌨️

Uruchamiaj, zatrzymuj i obserwuj wszystko poleceniami tekstowymi albo pozwól programowi działać bez okna, na przykład na domowym serwerze. Steam musi tam działać i być zalogowany. Może z tego korzystać tylko ten komputer i twoje konto użytkownika.

Pomyśl o oknie jak o desce rozdzielczej samochodu. Wiersz poleceń to pilot do auta, a tryb serwera to ten sam silnik bez deski rozdzielczej.

> Tylko program Python (od 1.5.5), Windows, macOS i Linux. Ustawienia i postępy są te same co w oknie.

## Gdzie jest polecenie?

*Ustawienia → Wiersz poleceń i tryb serwera* pokazuje dokładny wiersz dla twojego komputera. Ogólnie:

| | Polecenie |
|---|---|
| Windows (w folderze programu) | `steam-idle.cmd status` |
| Windows PowerShell | `& "C:\…\steam-idle.cmd" status` |
| Linux (.deb, .tar.gz) | `steam-idle status` |
| Linux (.AppImage) | `./SteamIdleAutomation-….AppImage --cli status` |
| macOS | `"/Applications/SteamIdleAutomation.app/Contents/MacOS/SteamIdleAutomation" --cli status` |
| Python (z kodu źródłowego) | `python -m steam_idle.cli status` |

## Polecenia

| Polecenie | Co robi |
|---|---|
| `steam-idle status` | pokazuje, co działa, jak daleko jest i kiedy się skończy |
| `steam-idle start playtime` | uruchamia nabijanie czasu gry |
| `steam-idle start achievements --yes` | uruchamia odblokowywanie osiągnięć, tylko z `--yes` |
| `steam-idle stop` | zatrzymuje jedną funkcję lub wszystko |
| `steam-idle game 220` | uruchamia pojedynczą grę albo ją zatrzymuje, jeśli działa |
| `steam-idle slots 10` | 10 gier naraz |
| `steam-idle list` | wyświetla gry; także `running`, `open`, `done`, `checked` |
| `steam-idle log` | pokazuje ostatnie wiersze dziennika |
| `steam-idle remote on` | włącza pilota w telefonie, pokazuje adres, kod i kod QR |
| `steam-idle relay show` | pilot poza domem: także `setup`, `test`, `on`, `off`, `remove` |
| `steam-idle relay pair` (2.7.2) | kod QR, który paruje telefon z dowolnego miejsca (`--no-qr`: tylko link) |
| `steam-idle notify-test` | wiadomość testowa na Discord, Telegram, Home Assistant lub własny adres (`discord`, `telegram`, `home`, `web`) |
| `steam-idle phones` | pokazuje sparowane telefony; dla jednego także `role`, `rename` i `remove` |
| `steam-idle config list` · `steam-idle config set KEY VALUE` | wyświetla ustawienia lub zmienia jedno |
| `steam-idle check` | sprawdza Steam, logowanie i folder danych |
| `steam-idle quit` | kończy tryb serwera i porządnie zamyka jego gry |

`--json` podaje odpowiedź dla skryptów, `--help` objaśnia każde polecenie.

## Kody wyjścia dla skryptów

| Kod | Znaczenie |
|---|---|
| 0 | gotowe |
| 1 | odmowa albo wystąpił błąd |
| 2 | błędne polecenie |
| 3 | nie działa ani okno, ani tryb serwera |
| 4 | nie ma Steam albo nikt nie jest zalogowany |
| 5 | program już działa |

## Tryb serwera: bez żadnego okna

Steam musi być otwarty i zalogowany na tym komputerze. Potem:

```bash
steam-idle serve playtime
```

Cała reszta pochodzi z ustawień; `steam-idle serve --help` wyświetla opcje na jedno uruchomienie. Gdy Steam się zamknie lub wyloguje, serwer robi pauzę, a potem sam działa dalej. *Ctrl+C* lub `steam-idle quit` kończy go porządnie.

`steam-idle serve playtime --playlist "Name"` uruchamia playlistę po nazwie. `paid` bierze tylko płatne gry, `library` całą bibliotekę. (2.0.8) `free` bierze tylko darmowe gry, `free-first` i `paid-first` jeden rodzaj po drugim. `touch` uruchamia każdą grę na kilka minut. (3.0.3)

Automatyczny start w Linuksie: zapisz to jako `~/.config/systemd/user/steam-idle.service` i wykonaj `systemctl --user enable --now steam-idle`.

```ini
[Unit]
Description=Steam Idle Automation

[Service]
ExecStart=%h/.local/bin/steam-idle serve playtime
Restart=on-failure
TimeoutStopSec=60

[Install]
WantedBy=default.target
```

## Docker 🐳

1. Pobierz [compose.yml](https://github.com/Rheinwolf/steam-idle-automation/blob/main/packaging/server/compose.yml) i uruchom: `docker compose up -d`.
2. `docker compose logs` pokazuje hasło do okna w przeglądarce.
3. Otwórz `http://localhost:6080/vnc.html`, zgódź się na instalację Steam i zaloguj się samodzielnie, z opcją „Zapamiętaj mnie”. Program nigdy nie robi tych kroków za ciebie i nigdy nie widzi twojego hasła.
4. Od teraz działa samo. Podgląd: `docker compose exec steam-idle steam-idle status`.
5. Aktualizacja: `docker compose pull && docker compose up -d`. Steam, logowanie i postępy zostają w wolumenie.

## Co nie działa

- **Nieprzetestowane z prawdziwym kontem:** start, okno Steam, strona logowania i porządne zamknięcie są przetestowane w kontenerze. Logowanie i nabijanie czasu tam nie, bo komputer testowy twórców nie ma konta Steam.
- Bez Steam nic nie działa: Steam musi być uruchomiony i zalogowany, także na serwerze. Czasem Steam chce ponownego logowania; wtedy powtórz krok 3.
- Free Packages i karty wymagają okna, bo używają logowania w przeglądarce.
- Obraz wymaga procesora x86-64. Na Raspberry Pi nie zadziała.
- Steam buduje własną piaskownicę, dlatego kontener potrzebuje `seccomp=unconfined` (w Ubuntu 24.04 także `apparmor=unconfined`). Ściany kontenera są przez to trochę cieńsze.

## Bezpieczeństwo

- Z wiersza poleceń może korzystać tylko ten komputer i twoje konto użytkownika.
- Odblokowywanie osiągnięć za każdym razem wymaga `--yes` i można go całkiem zabronić w ustawieniach.
- Nigdy nie otwieraj portu 6080 do internetu: kto wejdzie, siedzi przed twoim kontem Steam. Z innego komputera użyj `ssh -L 6080:localhost:6080 user@server`.
- Klucze i hasła nigdy nie są pokazywane. Wpisz je przez `steam-idle config set KEY --stdin`, wtedy nie trafią do historii poleceń.
