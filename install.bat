@echo off
python "%~dp0install.py"
if errorlevel 1 (
    echo.
    echo Failed to run install.py
    echo Please make sure Python is installed and on your PATH.
    echo.
    pause
)
