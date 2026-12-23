@echo off
setlocal EnableExtensions
chcp 65001 >nul
title NGÔI SAO XANH VOICE STUDIO
cd /d "%~dp0"
set "ROOT=%CD%"
set "PYEXE="
echo ================================================================
echo              NGOI SAO XANH VOICE STUDIO
echo ================================================================
echo.

:: Build giao dien neu ZIP chua co dist; chi can lam mot lan.
set "FRONTEND_DIR=app-desktop\cit-voice-app"
set "FRONTEND_READY=0"
if exist "%FRONTEND_DIR%\dist\index.html" if exist "%FRONTEND_DIR%\node_modules\.bin\tsc.cmd" if exist "%FRONTEND_DIR%\node_modules\.bin\vite.cmd" set "FRONTEND_READY=1"

:: Khong chi kiem tra node_modules co ton tai: ZIP cu co the chua node_modules hong/thieu.
if not "%FRONTEND_READY%"=="1" (
    echo [1/3] Dang khoi phuc va build giao dien...
    where npm.cmd >nul 2>&1
    if errorlevel 1 (
        echo [LOI] Khong tim thay Node.js/npm. Cai Node.js roi mo lai.
        pause
        exit /b 1
    )
    pushd "%FRONTEND_DIR%"
    if not exist "package-lock.json" (
        echo [LOI] Thieu package-lock.json; dung lai de tranh cai dependency khong khoa phien ban.
        popd
        pause
        exit /b 1
    )
    call npm.cmd ci --no-audit --no-fund
    if errorlevel 1 goto FRONTEND_FAIL
    call npm.cmd run build
    if errorlevel 1 goto FRONTEND_FAIL
    popd
)

:: Tai su dung moi truong Python cu neu du cac goi bat buoc.
if exist "%ROOT%\.venv\Scripts\python.exe" (
    "%ROOT%\.venv\Scripts\python.exe" -c "import fastapi,uvicorn,numpy,soundfile,onnxruntime,sea_g2p,webview,huggingface_hub,tokenizers,kaldi_native_fbank,soxr" >nul 2>&1
    if not errorlevel 1 set "PYEXE=%ROOT%\.venv\Scripts\python.exe"
)
if not defined PYEXE if exist "%ROOT%\..\DNGOI_SAO_XANH_VOICE_STUDIO_BACKUP\.venv\Scripts\python.exe" (
    "%ROOT%\..\DNGOI_SAO_XANH_VOICE_STUDIO_BACKUP\.venv\Scripts\python.exe" -c "import fastapi,uvicorn,numpy,soundfile,onnxruntime,sea_g2p,webview,huggingface_hub,tokenizers,kaldi_native_fbank,soxr" >nul 2>&1
    if not errorlevel 1 set "PYEXE=%ROOT%\..\DNGOI_SAO_XANH_VOICE_STUDIO_BACKUP\.venv\Scripts\python.exe"
)

:: Neu moi truong trong project va BACKUP deu thieu goi runtime, tao/sua .venv theo lockfile.
if not defined PYEXE (
    echo [2/3] Dang dong bo thu vien Python theo uv.lock...
    where uv.exe >nul 2>&1
    if errorlevel 1 (
        echo [LOI] Khong tim thay uv va moi truong BACKUP khong du dieu kien.
        pause
        exit /b 1
    )
    if not exist "uv.lock" (
        echo [LOI] Thieu uv.lock; khong the dam bao dependency dong nhat.
        pause
        exit /b 1
    )
    uv sync --frozen --group desktop
    if errorlevel 1 (
        echo [LOI] Dong bo Python that bai. Xem loi uv phia tren; khong xoa .venv cu.
        pause
        exit /b 1
    )
    set "PYEXE=%ROOT%\.venv\Scripts\python.exe"
    "%ROOT%\.venv\Scripts\python.exe" -c "import fastapi,uvicorn,numpy,soundfile,onnxruntime,sea_g2p,webview,huggingface_hub,tokenizers,kaldi_native_fbank,soxr"
    if errorlevel 1 (
        echo [LOI] Moi truong vua dong bo van thieu module runtime.
        pause
        exit /b 1
    )
)

echo [3/3] Dang khoi dong ung dung...
echo Python: %PYEXE%
"%PYEXE%" -m apps.desktop_app
if errorlevel 1 (
    echo.
    echo [LOI] Ung dung gap loi. Nhat ky: cit-voice-studio.log
    pause
    exit /b 1
)
exit /b 0

:FRONTEND_FAIL
echo [LOI] Khong build duoc giao dien React.
popd
pause
exit /b 1
