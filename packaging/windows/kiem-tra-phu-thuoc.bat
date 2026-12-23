@echo off
setlocal
set ROOT=%~dp0..\..
for %%I in ("%ROOT%") do set ROOT=%%~fI
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0kiem-tra-phu-thuoc.ps1"
set RC=%ERRORLEVEL%
echo.
if not "%RC%"=="0" echo Co dependency con thieu. Xem bang ket qua phia tren.
pause
exit /b %RC%
