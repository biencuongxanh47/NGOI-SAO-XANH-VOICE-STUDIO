@echo off
setlocal
cd /d "%~dp0\..\.."
set "PYEXE=python"
if exist ".venv\Scripts\python.exe" set "PYEXE=.venv\Scripts\python.exe"
"%PYEXE%" scripts\kiem_tra_model_vieneu.py
set "RC=%ERRORLEVEL%"
echo.
if "%RC%"=="0" (echo Model va codec da du file.) else (echo Chua du file model. Khong co du lieu nao bi xoa hoac tai lai.)
pause
exit /b %RC%
