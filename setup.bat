@echo off
echo ============================================================
echo Virtual Mouse - Python 3.12 Environment Setup
echo ============================================================
echo.

REM Check if Python 3.12 is installed
py -3.12 --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python 3.12 is not installed!
    echo.
    echo Please install Python 3.12 from: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo [1/4] Python 3.12 found!
py -3.12 --version
echo.

REM Create virtual environment
echo [2/4] Creating virtual environment with Python 3.12...
py -3.12 -m venv venv_mouse
if errorlevel 1 (
    echo [ERROR] Failed to create virtual environment!
    pause
    exit /b 1
)
echo     Virtual environment created successfully!
echo.

REM Activate and install dependencies
echo [3/4] Installing dependencies...
call venv_mouse\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies!
    pause
    exit /b 1
)
echo     Dependencies installed successfully!
echo.

echo [4/4] Setup complete!
echo.
echo ============================================================
echo Next Steps:
echo ============================================================
echo 1. Run "run.bat" to start the virtual mouse
echo 2. Or manually activate: venv_mouse\Scripts\activate.bat
echo 3. Then run: python virtual_mouse.py
echo ============================================================
echo.
pause
