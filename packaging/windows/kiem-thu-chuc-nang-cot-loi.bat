@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0..\.."
set "PYTHON=python"
if exist ".venv\Scripts\python.exe" set "PYTHON=.venv\Scripts\python.exe"
if not exist "logs" mkdir "logs"
set "LOG=logs\kiem-thu-chuc-nang-cot-loi.log"
echo NGOI SAO XANH VOICE STUDIO - KIEM THU CHUC NANG COT LOI > "%LOG%"
echo Thoi diem: %DATE% %TIME% >> "%LOG%"
echo. >> "%LOG%"
%PYTHON% -m pytest tests/test_audio_file_audit.py tests/test_history_store.py tests/test_long_text_splitter.py tests/test_prosody_tts.py -q >> "%LOG%" 2>&1
set "RESULT=%ERRORLEVEL%"
type "%LOG%"
echo.
if "%RESULT%"=="0" (
  echo KET QUA: CAC NHOM TEST CHON LOC DA DAT.
) else (
  echo KET QUA: CO TEST THAT BAI HOAC THIEU THU VIEN. XEM LOG.
)
echo Log: %LOG%
pause
exit /b %RESULT%
