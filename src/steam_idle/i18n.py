"""User interface texts. English is the default; add a language by adding a dict."""

from __future__ import annotations

import locale

TEXTS = {
    "en": {
        "title": "Steam Idle Automation",
        "api_key": "Steam Web API key",
        "steam_id": "SteamID64",
        "hours_per_game": "Hours per game",
        "max_parallel": "Games at the same time (1–32)",
        "skip_above_hours": "Skip games above (hours, 0 = off)",
        "excluded": "Excluded AppIDs",
        "achievements": "Unlock achievements (cannot be undone easily)",
        "test_appid": "Test AppID",
        "language": "Language",
        "show": "Show list",
        "test": "Test (2 min)",
        "start": "Start",
        "stop": "Stop",
        "reset": "Reset done list",
        "show_key": "show",
        "status": "Running: {running}   Done: {done}   Total: {total}",
        "idle": "Ready.",
        "loading": "Loading your library from Steam …",
        "loaded": "{count} games in your library.",
        "list_title": "Games to idle",
        "list_summary": "{todo} games to idle · estimated total time: {duration}\nSkipped: {done} already done, {excluded} excluded, {playtime} above the playtime limit",
        "duration": "{days} d {hours} h",
        "invalid": "Please check these fields: {fields}",
        "dll_missing": "steam_api64.dll is missing. Copy it from any game folder (Steam\\steamapps\\common\\…) next to start.bat.",
        "confirm_reset": "Forget which games are already done?",
        "reset_done": "Done list cleared.",
        "started": "Started: {todo} games, {parallel} at the same time, {hours} h each.",
        "stopping": "Stopping all games …",
        "stopped": "All games stopped.",
        "finished": "All games are finished. 🎉",
        "nothing": "Nothing to do – every game is done, excluded or above the playtime limit.",
        "confirm_quit": "Games are still running. Stop them and quit?",
        "confirm_achievements": "Achievements will be unlocked for every game. This shows up on your Steam profile and is hard to undo. Continue?",
        "test_started": "Test started: AppID {appid} for 2 minutes.",
        "busy": "A run is already in progress.",
        "save": "Settings saved.",
    },
    "de": {
        "title": "Steam Idle Automation",
        "api_key": "Steam-Web-API-Key",
        "steam_id": "SteamID64",
        "hours_per_game": "Stunden pro Spiel",
        "max_parallel": "Spiele gleichzeitig (1–32)",
        "skip_above_hours": "Überspringen ab (Stunden, 0 = aus)",
        "excluded": "Ausgeschlossene AppIDs",
        "achievements": "Achievements freischalten (kaum rückgängig zu machen)",
        "test_appid": "Test-AppID",
        "language": "Sprache",
        "show": "Liste anzeigen",
        "test": "Test (2 Min.)",
        "start": "Start",
        "stop": "Stop",
        "reset": "Erledigt-Liste zurücksetzen",
        "show_key": "anzeigen",
        "status": "Laufend: {running}   Fertig: {done}   Gesamt: {total}",
        "idle": "Bereit.",
        "loading": "Lade deine Bibliothek von Steam …",
        "loaded": "{count} Spiele in deiner Bibliothek.",
        "list_title": "Spiele zum Abarbeiten",
        "list_summary": "{todo} Spiele zum Abarbeiten · geschätzte Gesamtdauer: {duration}\nÜbersprungen: {done} bereits erledigt, {excluded} ausgeschlossen, {playtime} über der Spielzeitgrenze",
        "duration": "{days} T {hours} Std.",
        "invalid": "Bitte prüfe diese Felder: {fields}",
        "dll_missing": "steam_api64.dll fehlt. Kopiere sie aus einem Spielordner (Steam\\steamapps\\common\\…) neben start.bat.",
        "confirm_reset": "Vergessen, welche Spiele schon erledigt sind?",
        "reset_done": "Erledigt-Liste geleert.",
        "started": "Gestartet: {todo} Spiele, {parallel} gleichzeitig, je {hours} Std.",
        "stopping": "Beende alle Spiele …",
        "stopped": "Alle Spiele beendet.",
        "finished": "Alle Spiele sind fertig. 🎉",
        "nothing": "Nichts zu tun – jedes Spiel ist erledigt, ausgeschlossen oder über der Spielzeitgrenze.",
        "confirm_quit": "Es laufen noch Spiele. Beenden und schließen?",
        "confirm_achievements": "Für jedes Spiel werden die Achievements freigeschaltet. Das sieht man auf deinem Steam-Profil und es ist kaum rückgängig zu machen. Fortfahren?",
        "test_started": "Test gestartet: AppID {appid} für 2 Minuten.",
        "busy": "Es läuft bereits ein Durchgang.",
        "save": "Einstellungen gespeichert.",
    },
}

LANGUAGE_NAMES = {"en": "English", "de": "Deutsch"}


def detect_language() -> str:
    try:
        code = (locale.getlocale()[0] or "").lower()
    except ValueError:
        code = ""
    if code.startswith(("de", "german")):
        return "de"
    return "en"


class Translator:
    def __init__(self, language: str = "") -> None:
        self.language = language if language in TEXTS else detect_language()

    def __call__(self, key: str, **values) -> str:
        text = TEXTS[self.language].get(key) or TEXTS["en"][key]
        return text.format(**values) if values else text
