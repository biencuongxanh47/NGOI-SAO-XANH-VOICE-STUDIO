@echo off
setlocal EnableExtensions
chcp 65001 >nul
title NGÔI SAO XANH VOICE STUDIO - CHẨN ĐOÁN BƯỚC 39
cd /d "%~dp0\..\.."
set "OUT=%CD%\BUOC_39_CHAN_DOAN_WINDOWS.txt"
(
 echo NGOI SAO XANH VOICE STUDIO - BAO CAO CHAN DOAN
 echo Thoi diem: %DATE% %TIME%
 echo Thu muc: %CD%
 echo.
 echo [WINDOWS]
 ver
 echo.
 echo [PYTHON]
 where py 2^>nul
 py -0p 2^>nul
 py -3.11 -c "import sys; print(sys.version); print(sys.executable)" 2^>nul
 echo.
 echo [UV]
 where uv 2^>nul
 uv --version 2^>nul
 echo.
 echo [NODE NPM]
 where node 2^>nul
 node --version 2^>nul
 where npm.cmd 2^>nul
 npm.cmd --version 2^>nul
 echo.
 echo [FRONTEND]
 if exist "app-desktop\cit-voice-app\package-lock.json" (echo package-lock: CO) else (echo package-lock: THIEU)
 if exist "app-desktop\cit-voice-app\node_modules\.bin\vite.cmd" (echo vite: CO) else (echo vite: THIEU)
 if exist "app-desktop\cit-voice-app\dist\index.html" (echo dist: CO) else (echo dist: THIEU)
 echo.
 echo [MODEL CACHE]
 if exist "%USERPROFILE%\.cache\huggingface\hub" (echo Hugging Face cache: CO) else (echo Hugging Face cache: KHONG THAY)
 if exist "..\DNGOI_SAO_XANH_VOICE_STUDIO_BACKUP\cit-voice-studio-main\models\hf_cache\hub" (echo Backup model cache: CO) else (echo Backup model cache: KHONG THAY)
 echo.
 echo [PROJECT ENV]
 if exist ".venv\Scripts\python.exe" (echo Project venv: CO) else (echo Project venv: THIEU)
 if exist "..\DNGOI_SAO_XANH_VOICE_STUDIO_BACKUP\.venv\Scripts\python.exe" (echo Backup venv: CO) else (echo Backup venv: THIEU)
) > "%OUT%" 2>&1

echo Da tao bao cao: %OUT%
echo Gui lai file nay neu can ho tro kiem tra tren Windows.
start notepad "%OUT%"
endlocal
