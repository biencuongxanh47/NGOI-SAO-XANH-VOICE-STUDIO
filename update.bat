@echo off
setlocal EnableExtensions
chcp 65001 >nul
title NGÔI SAO XANH VOICE STUDIO - Cập nhật môi trường
cd /d "%~dp0"

echo ================================================================
echo       NGOI SAO XANH VOICE STUDIO - CAP NHAT MOI TRUONG
echo ================================================================
echo.

rem Khong tu dong git pull khi chua co repository chinh thuc.
rem Tranh cap nhat nham tu repository CIT goc hoac remote khong duoc phe duyet.
if exist ".git\config" (
    for /f "usebackq delims=" %%R in (`git remote get-url origin 2^>nul`) do set "ORIGIN_URL=%%R"
    if defined ORIGIN_URL (
        echo [THONG TIN] Remote origin hien tai: %ORIGIN_URL%
        echo [LUU Y] Khong tu dong git pull. Hay chi cap nhat tu repository NGÔI SAO XANH da xac nhan.
    ) else (
        echo [THONG TIN] Chua cau hinh remote GitHub. Bo qua cap nhat ma nguon.
    )
) else (
    echo [THONG TIN] Day la ban source ZIP, chua co metadata Git. Bo qua git pull.
)

echo.
echo [+] Dong bo cac thu vien Python theo uv.lock...
where uv.exe >nul 2>&1
if errorlevel 1 (
    echo [LOI] Khong tim thay uv.exe. Khong tu dong tai va chay bo cai dat tu Internet.
    echo Hay su dung uv theo huong dan trong README khi can cai moi moi truong.
    pause
    exit /b 1
)
uv sync --frozen --group desktop
if errorlevel 1 (
    echo [LOI] uv sync that bai. Kiem tra ket noi va thong bao loi phia tren.
    pause
    exit /b 1
)

echo.
echo [OK] Da dong bo moi truong Python.
echo Luu y: thao tac nay khong cap nhat ma nguon va khong thay doi model VieNeu.
pause
exit /b 0
