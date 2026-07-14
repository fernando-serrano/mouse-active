@echo off
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo No existe .venv. Ejecuta install_offline.bat primero.
    pause
    exit /b 1
)

".venv\Scripts\python.exe" mouse_active.py
pause
