@echo off
rem Quick test: runs one game for 2 minutes. Steam must be running.
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo  Steam Idle Automation - worker test
echo  -----------------------------------
echo  Steam must be running and you must own the game.
echo  Tip: 480 = Spacewar, Valve's free test game that every account owns.
echo  Do NOT test with multiplayer/anti-cheat games (CS2, TF2, Dota 2, ...).
echo  (find any AppID in the game's store URL: store.steampowered.com/app/APPID)
echo.
set APPID=480
set /p APPID=AppID to test [480]: 
set PYTHONPATH=%~dp0src
python -m steam_idle.worker --appid %APPID% --minutes 2
echo.
echo  Done. Press any key to close this window.
pause >nul
