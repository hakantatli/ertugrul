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

echo === Bolum 4 QA Revizyon Kuyrugu (12 Sahne: 2 4 8 9 10 11 13 16 17 19 20 21) ===
echo Hedef ComfyUI: http://127.0.0.1:8189
echo.

if "%~1"=="" (
    %PYEXE% render_scenes.py --url http://127.0.0.1:8189 --scenes 2 4 8 9 10 11 13 16 17 19 20 21 --force --seed-offset 100
) else (
    %PYEXE% render_scenes.py %*
)

echo.
echo === Islem Bitti (Hata Kodu: %ERRORLEVEL%) ===
pause
