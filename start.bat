@echo off
rem Starts Steam Idle Automation without a console window.
cd /d "%~dp0"
set PYTHONPATH=%~dp0src
rem The phone remote encrypts with certificates from the "cryptography" package.
python -c "import cryptography" >nul 2>nul || python -m pip install --user --quiet -r requirements.txt
where pythonw >nul 2>nul
if %errorlevel%==0 (
    start "" pythonw -m steam_idle.app
) else (
    python -m steam_idle.app
    if errorlevel 1 pause
)
