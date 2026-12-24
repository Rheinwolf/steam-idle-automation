# Steam Idle Automation – animated Setup window

The window of the Windows Setup (`SteamIdleAutomation-vX.Y.Z-Windows-Setup.exe`, since v3.6.7).
The Setup shell `packaging/installer_combo.iss` unpacks it to the temp folder together with the
program's own Setup for the PC (x64 or ARM64) and starts it. The window shows what is installed,
what gets updated, runs that Setup silently and shows their progress live.

- `lib/app.dart` – the five pages (Welcome, Program, Check, Install, Done)
- `lib/backend_io.dart` – the Windows side (registry, running programs, silent Setup, log reading)
- `lib/ui/` – background with 3D grid floor, 3D coin logo, buttons, tilt cards, progress ring
- `flutter run -d chrome` or `flutter build web` shows the same window with a pretend PC
  (`?page=0..4`, `?lang=en`).

If the window cannot start, the Setup falls back to the classic Inno Setup wizard.
