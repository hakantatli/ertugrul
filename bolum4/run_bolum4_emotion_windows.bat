@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8

set PYEXE=python
where python >nul 2>nul
if errorlevel 1 (
    set PYEXE=py -3
)

echo === Bolum 4 Alt B2 Duygu Yukseltme Kuyrugu (11 Sahne: 3 4 8 11 13 21 22 32 36 37 39) ===
echo Hedef ComfyUI: http://127.0.0.1:8189
echo.

if "%~1"=="" (
    %PYEXE% render_scenes.py --url http://127.0.0.1:8189 --scenes 3 4 8 11 13 21 22 32 36 37 39 --force --seed-offset 300
) else (
    %PYEXE% render_scenes.py %*
)

echo.
echo === Islem Bitti (Hata Kodu: %ERRORLEVEL%) ===
pause
