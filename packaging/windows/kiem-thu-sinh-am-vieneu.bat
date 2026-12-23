@echo off
setlocal
cd /d "%~dp0\..\.."
set "PYEXE=python"
if exist ".venv\Scripts\python.exe" set "PYEXE=.venv\Scripts\python.exe"
"%PYEXE%" scripts\kiem_thu_sinh_am_vieneu.py
set "RC=%ERRORLEVEL%"
echo.
if "%RC%"=="0" (echo Da tao WAV kiem thu. Hay mo file de nghe.) else (echo Chua tao duoc WAV. Xem loi phia tren; model cu van duoc giu nguyen.)
pause
exit /b %RC%
