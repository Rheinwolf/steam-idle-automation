@echo off
rem Starts Steam Idle Automation without a console window.
cd /d "%~dp0"
set PYTHONPATH=%~dp0src
rem The phone remote and the AES-256 secrets (v3.7.9: Argon2id = cryptography >= 44) need "cryptography".
python -c "from cryptography.hazmat.primitives.kdf.argon2 import Argon2id; import qrcodegen" >nul 2>nul || python -m pip install --user --quiet --upgrade -r requirements.txt
rem The new window (Qt). Without it the classic Tk window opens.
python -c "import PySide6.QtWidgets, qfluentwidgets" >nul 2>nul || python -m pip install --user --quiet --upgrade -r requirements-qt.txt
where pythonw >nul 2>nul
if %errorlevel%==0 (
    start "" pythonw -m steam_idle.entry
) else (
    python -m steam_idle.entry
    if errorlevel 1 pause
)
