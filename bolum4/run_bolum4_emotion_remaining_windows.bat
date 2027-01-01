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

echo === Bolum 4 Kalan 27 Alt B2 Sahne Kuyrugu (11 Duygulu ve 4 Sessiz Base Sahne Korunur) ===
echo Hedef ComfyUI: http://127.0.0.1:8189
echo.

if not exist "Sahne\00.mp4" %PYEXE% render_scenes.py --url http://127.0.0.1:8189 --scenes 0

if "%~1"=="" (
    %PYEXE% render_scenes.py --url http://127.0.0.1:8189 --scenes 1 2 5 6 7 9 12 14 15 16 17 19 20 23 24 25 26 27 29 30 31 33 34 35 38 40 41 --force --seed-offset 400
) else (
    %PYEXE% render_scenes.py %*
)

echo.
echo === Islem Bitti (Hata Kodu: %ERRORLEVEL%) ===
pause
