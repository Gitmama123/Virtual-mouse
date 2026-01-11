@echo off
REM Quick activation script for the Python 3.12 environment

if not exist "venv_mouse\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found! Run setup.bat first.
    pause
    exit /b 1
)

echo Activating Python 3.12 virtual environment...
cmd /k "venv_mouse\Scripts\activate.bat"
