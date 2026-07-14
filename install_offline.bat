@echo off
setlocal
cd /d "%~dp0"

if not exist "vendor\wheels" (
    echo No existe la carpeta vendor\wheels con los paquetes offline.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    python -m venv .venv
)

".venv\Scripts\python.exe" -m pip install --no-index --find-links=vendor\wheels -r requirements.txt

echo.
echo Instalacion finalizada. Para ejecutar usa run_mouse_active.bat.
pause
