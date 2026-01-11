@echo off
echo ============================================================
echo Virtual Mouse - Quick Start
echo ============================================================
echo.

REM Check if virtual environment exists
if not exist "venv_mouse\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found!
    echo.
    echo Please run "setup.bat" first to create the environment.
    echo.
    pause
    exit /b 1
)

echo [*] Activating Python 3.12 virtual environment...
call venv_mouse\Scripts\activate.bat
echo.

echo [*] Starting Virtual Mouse...
echo.
python virtual_mouse.py

echo.
echo ============================================================
echo Virtual Mouse stopped.
echo ============================================================
pause
