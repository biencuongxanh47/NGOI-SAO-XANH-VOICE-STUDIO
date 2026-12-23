@echo off
setlocal
cd /d "%~dp0\..\.."
if "%~1"=="" (
  echo Keo tha file WAV hoac MP3 vao file BAT nay, hoac go:
  echo packaging\windows\kiem-tra-file-am-thanh.bat "duong-dan-file.wav"
  pause
  exit /b 2
)
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" scripts\kiem_tra_file_am_thanh.py "%~1"
) else (
  py -3 scripts\kiem_tra_file_am_thanh.py "%~1"
)
if errorlevel 1 echo Kiem tra that bai. File co the hong hoac sai dinh dang.
pause
