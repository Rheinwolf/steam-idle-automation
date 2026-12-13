@echo off
rem Starts Steam Idle Automation without a console window.
cd /d "%~dp0"
set PYTHONPATH=%~dp0src
where pythonw >nul 2>nul
if %errorlevel%==0 (
    start "" pythonw -m steam_idle.app
) else (
    python -m steam_idle.app
    if errorlevel 1 pause
)
