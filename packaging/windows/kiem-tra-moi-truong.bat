@echo off
setlocal
cd /d "%~dp0..\.."
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "packaging\windows\kiem-tra-moi-truong.ps1"
echo.
echo Bao cao duoc luu tai thu muc goc du an.
pause
