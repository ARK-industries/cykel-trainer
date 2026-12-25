@echo off
title Suito Mini-HUD Launcher
cd /d "%~dp0"

set "PY=python"
if exist "%LOCALAPPDATA%\Python\bin\python.exe" set "PY=%LOCALAPPDATA%\Python\bin\python.exe"

set "CHROME=C:\Program Files\Google\Chrome\Application\chrome.exe"
start "Suito Mini-HUD Server" /min "%PY%" -m http.server 8765 --bind 127.0.0.1
timeout /t 1 /nobreak >nul

if exist "%CHROME%" (
  start "" "%CHROME%" --app="http://127.0.0.1:8765"
) else (
  start "" "http://127.0.0.1:8765"
)
